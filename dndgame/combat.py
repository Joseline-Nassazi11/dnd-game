from typing import List
from dndgame.entity import Entity
from dndgame.dice import roll


class Combat:
    """Represents a combat encounter between two entities.

    Attributes:
        player (Entity): The player character.
        enemy (Entity): The enemy character.
        round (int): The current round number.
        initiative_order (List[Entity]): Order of turns based on initiative.
    """

    def __init__(self, player: Entity, enemy: Entity) -> None:
        self.player: Entity = player
        self.enemy: Entity = enemy
        self.round: int = 0
        self.initiative_order: List[Entity] = []

    def roll_initiative(self) -> List[Entity]:
        """Roll initiative for combat order.

        Returns:
            List[Entity]: Ordered list of entities based on initiative.
        """
        player_init = roll(20, 1) + self.player.get_modifier("DEX")
        enemy_init = roll(20, 1) + self.enemy.get_modifier("DEX")

        if player_init >= enemy_init:
            self.initiative_order = [self.player, self.enemy]
        else:
            self.initiative_order = [self.enemy, self.player]

        return self.initiative_order

    def attack(self, attacker: Entity, defender: Entity) -> int:
        """Perform an attack from attacker to defender.

        Args:
            attacker (Entity): The entity performing the attack.
            defender (Entity): The entity being attacked.

        Returns:
            int: Damage dealt to the defender.
        """
        attack_roll = roll(20, 1) + attacker.get_modifier("STR")
        weapon_max_damage = 6

        if attack_roll >= defender.armor_class:
            damage = max(1, roll(weapon_max_damage, 1))  # Ensure minimum damage 1
            defender.hp -= damage
            return damage

        return 0

    def run(self) -> None:
        """Run combat until one participant reaches 0 HP.

        The combat loop continues in initiative order, alternating attacks
        between player and enemy, until either entity dies.
        """
        self.roll_initiative()

        while self.player.is_alive() and self.enemy.is_alive():
            for attacker in self.initiative_order:
                defender = self.enemy if attacker is self.player else self.player

                self.attack(attacker, defender)

                # Stop combat immediately when someone dies
                if not defender.is_alive():
                    return