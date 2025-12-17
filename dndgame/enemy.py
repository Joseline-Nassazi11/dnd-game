from dndgame.entity import Entity

class Enemy(Entity):
    """Represents an enemy in combat."""

    def __init__(self, name: str, hp: int, armor_class: int) -> None:
        stats = {
            "STR": 10,
            "DEX": 10,
            "CON": 10,
        }
        super().__init__(
            name=name,
            stats=stats,
            hp=hp,
            armor_class=armor_class,
        )

    def is_alive(self) -> bool:
        """Check if the enemy is still alive."""
        return self.hp > 0
