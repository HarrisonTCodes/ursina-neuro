import unittest

from ursina import Vec3, color, scene

from ursina_neuro.branches import NODE_TYPE_COLORS
from ursina_neuro.soma import SomaEntity
from ursina_neuro.swc import NodeType, Soma

SOMA = Soma(Vec3(10, 20, 30), 5)


class TestSomaEntity(unittest.TestCase):
    def test_geometry(self):
        entity = SomaEntity(SOMA, resolution=16)
        center = Vec3(*scene.getRelativePoint(entity.model, Vec3(0, 0, 0)))

        self.assertAlmostEqual((center - SOMA.position).length(), 0, places=3)
        self.assertEqual(len(entity.model.vertices), 16)
        for vert in entity.model.vertices:
            self.assertAlmostEqual(Vec3(*vert).length(), SOMA.radius, places=3)

    def test_color(self):
        custom = SomaEntity(SOMA, type_color_map={NodeType.SOMA: color.yellow})

        self.assertEqual(SomaEntity(SOMA).color, NODE_TYPE_COLORS[NodeType.SOMA])
        self.assertEqual(custom.color, color.yellow)
