import unittest

from ursina import Vec3, color, scene

from ursina_neuro.branches import NODE_TYPE_COLORS
from ursina_neuro.soma import SomaEntity
from ursina_neuro.swc import Node, NodeType, Skeleton


def make_skeleton(*nodes: Node) -> Skeleton:
    return Skeleton({node.id: node for node in nodes}, {node.id: [] for node in nodes})


class TestSomaEntity(unittest.TestCase):
    def assert_soma(self, entity: SomaEntity, position: Vec3, radius: float):
        center = Vec3(*scene.getRelativePoint(entity.model, Vec3(0, 0, 0)))
        self.assertAlmostEqual((center - position).length(), 0, places=3)
        for vert in entity.model.vertices:
            self.assertAlmostEqual(Vec3(*vert).length(), radius, places=3)

    def test_three_point_soma_uses_center(self):
        skeleton = make_skeleton(
            Node(1, NodeType.SOMA, Vec3(10, 20, 30), 5, None),
            Node(2, NodeType.SOMA, Vec3(10, 25, 30), 5, 1),
            Node(3, NodeType.SOMA, Vec3(10, 15, 30), 5, 1),
        )

        self.assert_soma(SomaEntity(skeleton), Vec3(10, 20, 30), 5)

    def test_chain_soma_uses_average(self):
        skeleton = make_skeleton(
            Node(1, NodeType.SOMA, Vec3(0, 0, 0), 3, None),
            Node(2, NodeType.SOMA, Vec3(0, 3, 0), 4, 1),
            Node(3, NodeType.SOMA, Vec3(0, 6, 0), 3, 2),
            Node(4, NodeType.DENDRITE, Vec3(0, 99, 0), 8, 3),
        )

        self.assert_soma(SomaEntity(skeleton), Vec3(0, 3, 0), 4)

    def test_contour_soma_uses_average_distance(self):
        skeleton = make_skeleton(
            Node(1, NodeType.SOMA, Vec3(15, 10, 0), 0.1, None),
            Node(2, NodeType.SOMA, Vec3(10, 15, 0), 0.1, 1),
            Node(3, NodeType.SOMA, Vec3(5, 10, 0), 0.1, 2),
            Node(4, NodeType.SOMA, Vec3(10, 5, 0), 0.1, 3),
        )

        self.assert_soma(SomaEntity(skeleton), Vec3(10, 10, 0), 5)

    def test_color(self):
        skeleton = make_skeleton(Node(1, NodeType.SOMA, Vec3(0, 0, 0), 1, None))
        custom = SomaEntity(skeleton, type_color_map={NodeType.SOMA: color.yellow})

        self.assertEqual(SomaEntity(skeleton).color, NODE_TYPE_COLORS[NodeType.SOMA])
        self.assertEqual(custom.color, color.yellow)

    def test_no_soma(self):
        skeleton = make_skeleton(Node(1, NodeType.DENDRITE, Vec3(0, 0, 0), 1, None))

        with self.assertRaisesRegex(ValueError, "no soma"):
            SomaEntity(skeleton)
