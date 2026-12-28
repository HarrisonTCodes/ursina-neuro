from ursina import Entity, Mesh

from ursina_neuro.swc import Morphology


class MorphologyEntity(Entity):
    """
    Morphology as a 3D mesh and Ursina entity.
    """

    def __init__(self, morphology: Morphology, thickness: float = 2, *args, **kwargs):
        """
        Create an entity to visualise a morphology.

        Args:
            morphology: Morphology to visualise.
            thickness: Thickness of the lines.
            *args: Arguments passed to constructor for the entity.
            **kwargs: Keyword arguments passed to constructor for the entity.
        """

        if thickness <= 0:
            raise ValueError("Thickness must be positive")

        nodes = morphology.nodes.values()
        verts = [node.position for node in nodes]

        vert_indices = {node.id: index for index, node in enumerate(nodes)}
        lines = [
            (vert_indices[node.parent_id], vert_indices[node.id])
            for node in nodes
            if node.parent_id is not None
        ]

        mesh = Mesh(mode="line", vertices=verts, triangles=lines, thickness=thickness)
        super().__init__(model=mesh, *args, **kwargs)
