from typing import Dict
from dndgame.entity import Entity
from dndgame.dice import roll


class Character(Entity):
    """Represents a player character."""

    def __init__(self, name: str, race: str, base_hp: int) -> None:
        self.race: str = race
        self.base_hp: int = base_hp

        stats: Dict[str, int] = {}

        super().__init__(
            name=name,
            stats=stats,
            hp=base_hp,
            armor_class=10,
        )

        self.level: int = 1

    def get_modifier(self, stat: str) -> int:
        """Calculate ability modifier."""
        return (self.stats[stat] - 10) // 2

    def roll_stats(self) -> None:
        """Roll stats and initialize HP."""
        stats = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
        for stat in stats:
            self.stats[stat] = roll(6, 3)

        self.max_hp = self.base_hp + self.get_modifier("CON")
        self.hp = self.max_hp

    def apply_racial_bonuses(self) -> None:
        """Apply racial stat bonuses."""
        if self.race == "Dwarf":
            self.stats["CON"] += 2
        elif self.race == "Elf":
            self.stats["DEX"] += 2
        elif self.race == "Human":
            for stat in self.stats:
                self.stats[stat] += 1
