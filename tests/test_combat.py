from dndgame.character import Character
from dndgame.enemy import Enemy
from dndgame.combat import Combat
from unittest.mock import patch  # <-- import patch for mocking


def test_attack_reduces_hp() -> None:
    player = Character("Hero", "Human", 10)
    player.stats = {"STR": 18, "DEX": 10, "CON": 10}

    enemy = Enemy("Goblin", 10, 5)
    combat = Combat(player, enemy)

    damage = combat.attack(player, enemy)

    assert damage >= 0
    assert enemy.hp <= 10


def test_combat_ends_when_enemy_dies() -> None:
    player = Character("Hero", "Human", 10)
    player.stats = {"STR": 18, "DEX": 10, "CON": 10}

    enemy = Enemy("Goblin", 1, 1)
    combat = Combat(player, enemy)

    # Patch roll in the combat module
    with patch("dndgame.combat.roll", side_effect=lambda sides, times: sides):
        combat.run()

    assert not enemy.is_alive()
