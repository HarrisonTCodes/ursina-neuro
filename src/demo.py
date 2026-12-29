from os import path

from ursina import EditorCamera, Ursina, scene

from ursina_neuro.morphology import Morphology


def main():
    app = Ursina(borderless=False)
    # Ursina >=8.2 default fog renders everything black on macOS, catch here
    scene.clearFog()

    base_dir = path.dirname(__file__)
    morphology = Morphology(path.join(base_dir, "..", "assets", "Bub_5-19_c1_V2.swc"))

    bounds = morphology.branches_entity.model_bounds
    editor_camera = EditorCamera(position=bounds.center)
    editor_camera.target_z = -2 * max(bounds.size)

    app.run()


if __name__ == "__main__":
    main()
