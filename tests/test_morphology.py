import tempfile
import unittest
from os import path

from ursina import Vec3, color, scene

from ursina_neuro.morphology import Morphology
from ursina_neuro.swc import NodeType

ASSETS_DIR = path.join(path.dirname(__file__), "..", "assets")


class TestMorphology(unittest.TestCase):
    def load(self, content: str, **kwargs) -> Morphology:
        with tempfile.TemporaryDirectory() as directory:
            filepath = path.join(directory, "cell.swc")
            with open(filepath, "w") as file:
                file.write(content)
            return Morphology(filepath, **kwargs)

    def test_real_cell(self):
        morphology = Morphology(path.join(ASSETS_DIR, "cnic_001.swc"))
        mesh = morphology.branches_entity.model

        self.assertEqual(len(mesh.vertices), 1274)
        self.assertEqual(len(mesh.triangles), 1273)
        self.assertEqual(
            morphology.entities, [morphology.branches_entity, morphology.soma_entity]
        )

    def test_no_soma(self):
        morphology = self.load("1 3 0 0 0 1 -1\n2 3 1 0 0 1 1\n")

        self.assertIsNone(morphology.soma_entity)
        self.assertEqual(morphology.entities, [morphology.branches_entity])

    def test_options_passed_to_entities(self):
        morphology = self.load(
            "1 1 0 0 0 1 -1\n2 3 5 0 0 1 1\n",
            branches_thickness=5,
            type_color_map={NodeType.SOMA: color.yellow},
        )

        self.assertEqual(morphology.branches_entity.model.thickness, 5)
        self.assertEqual(morphology.branches_entity.model.colors[0], color.yellow)
        self.assertEqual(morphology.soma_entity.color, color.yellow)

    def test_soma_stays_on_branches_when_transformed(self):
        morphology = self.load(
            "1 1 10 20 30 4 -1\n2 3 50 0 0 1 1\n",
            position=(100, -50, 25),
            rotation=(10, 40, 30),
            scale=0.5,
        )
        soma = scene.getRelativePoint(morphology.soma_entity.model, Vec3(0, 0, 0))
        branches = scene.getRelativePoint(morphology.branches_entity, Vec3(10, 20, 30))

        self.assertAlmostEqual((soma - branches).length(), 0, places=3)
        self.assertGreater((soma - Vec3(10, 20, 30)).length(), 1)
