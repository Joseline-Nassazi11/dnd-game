from dndgame.entity import Entity


def test_get_modifier() -> None:
    entity = Entity(
        name="Test",
        stats={"STR": 14},
        hp=10,
        armor_class=10,
    )
    assert entity.get_modifier("STR") == 2


def test_is_alive() -> None:
    entity = Entity(
        name="Test",
        stats={"STR": 10},
        hp=1,
        armor_class=10,
    )
    assert entity.is_alive() is True
    entity.hp = 0
    assert entity.is_alive() is False
