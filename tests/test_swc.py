import tempfile
import unittest
from os import path

from ursina import Vec3

from ursina_neuro.swc import NodeType, Skeleton

ASSETS_DIR = path.join(path.dirname(__file__), "..", "assets")


class TestFromSwc(unittest.TestCase):
    def parse(self, content: str) -> Skeleton:
        with tempfile.TemporaryDirectory() as directory:
            filepath = path.join(directory, "cell.swc")
            with open(filepath, "w") as file:
                file.write(content)
            return Skeleton.from_swc(filepath)

    def test_real_cell(self):
        skeleton = Skeleton.from_swc(path.join(ASSETS_DIR, "cnic_001.swc"))
        nodes = skeleton.nodes.values()
        child_counts = [len(ids) for ids in skeleton.children.values()]

        self.assertEqual(len(nodes), 1274)
        self.assertEqual(sum(node.type == NodeType.SOMA for node in nodes), 3)
        self.assertEqual(sum(node.type == NodeType.DENDRITE for node in nodes), 844)
        self.assertEqual(
            sum(node.type == NodeType.APICAL_DENDRITE for node in nodes), 427
        )
        self.assertEqual(sum(node.parent_id is None for node in nodes), 1)
        self.assertEqual(sum(count > 1 for count in child_counts), 47)
        self.assertEqual(sum(count == 0 for count in child_counts), 54)

    def test_child_listed_before_parent(self):
        skeleton = self.parse("# comment\n7 3 1 2 3 0.5 2\n\n2 1 0 0 0 4 -1\n")

        self.assertEqual(skeleton.children, {7: [], 2: [7]})
        self.assertEqual(skeleton.nodes[7].position, Vec3(1, 2, 3))
        self.assertEqual(skeleton.nodes[7].radius, 0.5)
        self.assertIsNone(skeleton.nodes[2].parent_id)

    def test_has_soma(self):
        self.assertTrue(self.parse("1 1 0 0 0 1 -1\n").has_soma)
        self.assertFalse(self.parse("1 3 0 0 0 1 -1\n").has_soma)

    def test_invalid_files(self):
        cases = {
            "no nodes": "# only a comment\n",
            "malformed": "1 1 0 0 0\n",
            "duplicate": "1 1 0 0 0 1 -1\n1 3 1 0 0 1 -1\n",
            "missing parent": "1 1 0 0 0 1 99\n",
        }
        for message, content in cases.items():
            with self.subTest(message):
                with self.assertRaisesRegex(ValueError, message):
                    self.parse(content)
