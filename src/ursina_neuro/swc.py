from dataclasses import dataclass
from enum import IntEnum
from os import PathLike

from ursina import Vec3


class NodeType(IntEnum):
    """
    Standard SWC node types.
    """

    UNDEFINED = 0
    SOMA = 1
    AXON = 2
    DENDRITE = 3
    APICAL_DENDRITE = 4
    CUSTOM = 5
    UNSPECIFIED_NEURITE = 6
    GLIAL_PROCESS = 7


@dataclass(frozen=True, slots=True)
class Node:
    """
    A single traced point of a skeleton.

    Attributes:
        id: File-unique identifier of the node.
        type: SWC type (see NodeType for standard values).
        position: Coordinates (typically in micrometres).
        radius: Half-thickness at the node (typically in micrometres).
        parent_id: ID of the node this one connects to (None for a root).
    """

    id: int
    type: int
    position: Vec3
    radius: float
    parent_id: int | None


@dataclass(frozen=True, slots=True)
class Soma:
    """
    The cell body (soma) of a skeleton, approximated as a sphere.

    Attributes:
        position: Coordinates of the center (typically in micrometres).
        radius: Radius of the sphere (typically in micrometres).
    """

    position: Vec3
    radius: float


@dataclass
class Skeleton:
    """
    The traced shape of a neural cell, as one or more trees of nodes.

    Attributes:
        nodes: Map of node IDs to nodes.
        children: Map of node IDs to IDs of their child nodes (empty for tips).
    """

    nodes: dict[int, Node]
    children: dict[int, list[int]]

    @property
    def soma(self) -> Soma | None:
        """
        Soma derived from the soma nodes (None if there are none).
        """

        nodes = [node for node in self.nodes.values() if node.type == NodeType.SOMA]
        if not nodes:
            return None

        center = sum((node.position for node in nodes), Vec3(0, 0, 0)) / len(nodes)
        radius = max(
            sum((node.position - center).length() for node in nodes) / len(nodes),
            max(node.radius for node in nodes),
        )
        return Soma(center, radius)

    @classmethod
    def from_swc(cls, filepath: str | PathLike[str]) -> "Skeleton":
        """
        Parse a skeleton from an SWC file.

        Args:
            filepath: Path to the SWC file.

        Returns:
            The parsed skeleton.
        """

        # Parse out nodes
        nodes: dict[int, Node] = {}
        with open(filepath, encoding="utf-8", errors="replace") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.split("#", 1)[0].split()
                if not fields:
                    continue

                try:
                    node = cls._parse_node(fields)
                except ValueError as error:
                    raise ValueError(
                        f"{filepath}:{line_number}: malformed SWC line"
                    ) from error

                if node.id in nodes:
                    raise ValueError(
                        f"{filepath}:{line_number}: duplicate node ID {node.id}"
                    )
                nodes[node.id] = node

        if not nodes:
            raise ValueError(f"{filepath}: no nodes found")

        # Create map of parent to children
        children: dict[int, list[int]] = {node_id: [] for node_id in nodes}
        for node in nodes.values():
            if node.parent_id is None:
                continue
            if node.parent_id not in nodes:
                raise ValueError(
                    f"{filepath}: node {node.id} has missing parent {node.parent_id}"
                )
            children[node.parent_id].append(node.id)

        return cls(nodes, children)

    @staticmethod
    def _parse_node(fields: list[str]) -> Node:
        node_id, node_type, x, y, z, radius, parent_id = fields[:7]
        return Node(
            id=int(node_id),
            type=int(node_type),
            position=Vec3(float(x), float(y), float(z)),
            radius=float(radius),
            parent_id=None if int(parent_id) == -1 else int(parent_id),
        )
