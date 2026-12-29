from os import PathLike

from ursina import Color

from ursina_neuro.branches import BranchesEntity
from ursina_neuro.soma import SomaEntity
from ursina_neuro.swc import NodeType, Skeleton


class Morphology:
    """
    A class to represent the morphology of a neural cell and render it as Ursina entities.

    Attributes:
        skeleton: The parsed skeleton.
        branches_entity: Entity representing the branches.
        soma_entity: Entity representing the soma (None if there is no soma).
        entities: List of all structural entities (branches, soma if present).
    """

    def __init__(
        self,
        swc_filepath: str | PathLike[str],
        thickness: float = 2,
        soma_resolution: int = 32,
        type_color_map: dict[int, Color] = None,
        *args,
        **kwargs,
    ):
        """
        Parse an SWC file and create visualisation entities.

        Args:
            swc_filepath: Path to the SWC file.
            thickness: Thickness of the lines (default: 2).
            soma_resolution: Number of vertices in the soma circle (default: 32).
            type_color_map: Color mapping for node types (default: None).
            *args: Arguments passed to constructor for each entity.
            **kwargs: Keyword arguments passed to constructor for each entity.
        """

        # Parse skeleton
        self.skeleton = Skeleton.from_swc(swc_filepath)

        # Create entities
        self.entities = []

        self.branches_entity = BranchesEntity(
            self.skeleton, thickness, type_color_map, *args, **kwargs
        )
        self.entities.append(self.branches_entity)

        self.soma_entity = None
        if any(node.type == NodeType.SOMA for node in self.skeleton.nodes.values()):
            self.soma_entity = SomaEntity(
                self.skeleton, soma_resolution, type_color_map, *args, **kwargs
            )
            self.entities.append(self.soma_entity)
