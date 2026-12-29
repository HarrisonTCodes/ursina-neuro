from os import PathLike

from ursina import Color

from ursina_neuro.branches import BranchesEntity
from ursina_neuro.soma import SomaEntity
from ursina_neuro.swc import Skeleton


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
        branches_thickness: float = 2,
        soma_resolution: int = 32,
        type_color_map: dict[int, Color] = None,
        *args,
        **kwargs,
    ):
        """
        Parse an SWC file and create visualisation entities.

        Args:
            swc_filepath: Path to the SWC file.
            branches_thickness: Thickness of the branch lines (default: 2).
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
            self.skeleton, branches_thickness, type_color_map, *args, **kwargs
        )
        self.entities.append(self.branches_entity)

        self.soma_entity = None
        soma = self.skeleton.soma
        if soma is not None:
            self.soma_entity = SomaEntity(
                soma, soma_resolution, type_color_map, *args, **kwargs
            )
            self.entities.append(self.soma_entity)
