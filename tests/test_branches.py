import unittest

from ursina import Vec3, color

from ursina_neuro.branches import NODE_TYPE_COLORS, BranchesEntity
from ursina_neuro.swc import Node, NodeType, Skeleton

# Child listed before parent, and IDs do not match list indices
NODES = [
    Node(7, NodeType.DENDRITE, Vec3(1, 2, 3), 1, 2),
    Node(2, NodeType.SOMA, Vec3(0, 0, 0), 4, None),
    Node(9, NodeType.AXON, Vec3(4, 5, 6), 1, 2),
    Node(5, 42, Vec3(7, 8, 9), 1, 7),
]
SKELETON = Skeleton(
    {node.id: node for node in NODES}, {2: [7, 9], 7: [5], 9: [], 5: []}
)


class TestBranchesEntity(unittest.TestCase):
    def test_geometry(self):
        mesh = BranchesEntity(SKELETON, thickness=3).model

        self.assertEqual(mesh.mode, "line")
        self.assertEqual(mesh.thickness, 3)
        self.assertEqual(mesh.vertices, [node.position for node in NODES])
        self.assertEqual(mesh.triangles, [(1, 0), (1, 2), (0, 3)])

    def test_default_colors(self):
        mesh = BranchesEntity(SKELETON).model

        self.assertEqual(
            mesh.colors,
            [
                NODE_TYPE_COLORS[NodeType.DENDRITE],
                NODE_TYPE_COLORS[NodeType.SOMA],
                NODE_TYPE_COLORS[NodeType.AXON],
                color.white,
            ],
        )

    def test_type_color_map(self):
        type_color_map = {NodeType.AXON: color.yellow, 42: color.cyan}
        mesh = BranchesEntity(SKELETON, type_color_map=type_color_map).model

        self.assertEqual(
            mesh.colors,
            [
                NODE_TYPE_COLORS[NodeType.DENDRITE],
                NODE_TYPE_COLORS[NodeType.SOMA],
                color.yellow,
                color.cyan,
            ],
        )

    def test_invalid_thickness(self):
        for thickness in (0, -1):
            with self.subTest(thickness):
                with self.assertRaisesRegex(ValueError, "must be positive"):
                    BranchesEntity(SKELETON, thickness=thickness)
