from ursina import Circle, Color, Entity, Vec3

from ursina_neuro.branches import NODE_TYPE_COLORS
from ursina_neuro.swc import NodeType, Skeleton


class SomaEntity(Entity):
    """
    Soma as a camera-facing circle mesh and Ursina entity.
    """

    def __init__(
        self,
        skeleton: Skeleton,
        resolution: int = 32,
        type_color_map: dict[int, Color] = None,
        *args,
        **kwargs,
    ):
        """
        Create an entity to visualise the soma of a skeleton.

        Args:
            skeleton: Skeleton to visualise the soma of.
            resolution: Number of vertices in the circle.
            type_color_map: Color mapping for node types (default: None).
            *args: Arguments passed to constructor for the entity.
            **kwargs: Keyword arguments passed to constructor for the entity.
        """

        type_color_map = type_color_map or dict()

        soma_nodes = [
            node for node in skeleton.nodes.values() if node.type == NodeType.SOMA
        ]
        if not soma_nodes:
            raise ValueError("Skeleton has no soma")

        count = len(soma_nodes)
        center = sum((node.position for node in soma_nodes), Vec3(0, 0, 0)) / count
        radius = max(
            sum((node.position - center).length() for node in soma_nodes) / count,
            max(node.radius for node in soma_nodes),
        )

        super().__init__(
            model=Circle(resolution=resolution, radius=radius),
            origin=-center,
            color=type_color_map.get(NodeType.SOMA, NODE_TYPE_COLORS[NodeType.SOMA]),
            *args,
            **kwargs,
        )
        # Billboard the model (not entity) so it turns about the soma
        self.model.setBillboardPointEye()
