from dndgame.character import Character


def test_character_initialization() -> None:
    character = Character("Hero", "Human", 10)

    assert character.name == "Hero"
    assert character.race == "Human"
    assert character.level == 1


def test_apply_racial_bonuses_human() -> None:
    character = Character("Hero", "Human", 10)
    character.stats = {
        "STR": 10,
        "DEX": 10,
        "CON": 10,
        "INT": 10,
        "WIS": 10,
        "CHA": 10,
    }

    character.apply_racial_bonuses()

    assert all(value == 11 for value in character.stats.values())
