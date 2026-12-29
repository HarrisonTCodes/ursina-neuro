from ursina import Color, Entity, Mesh, color

from ursina_neuro.swc import NodeType, Skeleton

NODE_TYPE_COLORS = {
    NodeType.SOMA: color.rgb(1, 0, 0),
    NodeType.AXON: color.rgb(0.7, 0.7, 0.7),
    NodeType.DENDRITE: color.rgb(0, 1, 0),
    NodeType.APICAL_DENDRITE: color.rgb(1, 0, 1),
    NodeType.UNSPECIFIED_NEURITE: color.rgb(1, 0.6, 0.7),
    NodeType.GLIAL_PROCESS: color.rgb(0.2, 0.4, 1),
}


class BranchesEntity(Entity):
    """
    Branches as a 3D line mesh and Ursina entity.
    """

    def __init__(
        self,
        skeleton: Skeleton,
        thickness: float = 2,
        type_color_map: dict[int, Color] = None,
        *args,
        **kwargs,
    ):
        """
        Create an entity to visualise the branches of a skeleton.

        Args:
            skeleton: Skeleton to visualise the branches of.
            thickness: Thickness of the lines.
            type_color_map: Color mapping for node types (default: None).
            *args: Arguments passed to constructor for the entity.
            **kwargs: Keyword arguments passed to constructor for the entity.
        """

        if thickness <= 0:
            raise ValueError("Thickness must be positive")

        type_color_map = type_color_map or dict()

        nodes = skeleton.nodes.values()
        verts = [node.position for node in nodes]
        colors = [
            type_color_map.get(node.type, NODE_TYPE_COLORS.get(node.type, color.white))
            for node in nodes
        ]

        vert_indices = {node.id: index for index, node in enumerate(nodes)}
        lines = [
            (vert_indices[node.parent_id], vert_indices[node.id])
            for node in nodes
            if node.parent_id is not None
        ]

        mesh = Mesh(
            mode="line",
            vertices=verts,
            triangles=lines,
            colors=colors,
            thickness=thickness,
        )
        super().__init__(model=mesh, *args, **kwargs)
