from typing import Dict


class Entity:
    """Base class for all combat entities."""

    def __init__(
        self,
        name: str,
        stats: Dict[str, int],
        hp: int,
        armor_class: int,
    ) -> None:
        self.name: str = name
        self.stats: Dict[str, int] = stats
        self.hp: int = hp
        self.max_hp: int = hp
        self.armor_class: int = armor_class

    def get_modifier(self, stat: str) -> int:
        """Calculate ability modifier."""
        return (self.stats[stat] - 10) // 2

    def is_alive(self) -> bool:
        """Check if entity is alive."""
        return self.hp > 0

