from os import path

from ursina import EditorCamera, Ursina, scene

from ursina_neuro.morphology import MorphologyEntity
from ursina_neuro.swc import Morphology


def main():
    app = Ursina(borderless=False)
    # Ursina >=8.2 default fog renders everything black on macOS, catch here
    scene.clearFog()

    base_dir = path.dirname(__file__)
    morphology = Morphology.from_swc(
        path.join(base_dir, "..", "assets", "cnic_001.swc")
    )
    entity = MorphologyEntity(morphology)

    editor_camera = EditorCamera(position=entity.model_bounds.center)
    editor_camera.target_z = -2 * max(entity.model_bounds.size)

    app.run()


if __name__ == "__main__":
    main()
