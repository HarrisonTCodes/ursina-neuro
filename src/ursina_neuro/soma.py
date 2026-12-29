from ursina import Circle, Color, Entity

from ursina_neuro.branches import NODE_TYPE_COLORS
from ursina_neuro.swc import NodeType, Soma


class SomaEntity(Entity):
    """
    Soma as a camera-facing circle mesh and Ursina entity.
    """

    def __init__(
        self,
        soma: Soma,
        resolution: int = 32,
        type_color_map: dict[int, Color] = None,
        *args,
        **kwargs,
    ):
        """
        Create an entity to visualise a soma.

        Args:
            soma: Soma to visualise.
            resolution: Number of vertices in the circle.
            type_color_map: Color mapping for node types (default: None).
            *args: Arguments passed to constructor for the entity.
            **kwargs: Keyword arguments passed to constructor for the entity.
        """

        type_color_map = type_color_map or dict()

        super().__init__(
            model=Circle(resolution=resolution, radius=soma.radius),
            origin=-soma.position,
            color=type_color_map.get(NodeType.SOMA, NODE_TYPE_COLORS[NodeType.SOMA]),
            *args,
            **kwargs,
        )
        # Billboard the model (not entity) so it turns about the soma
        self.model.setBillboardPointEye()
