from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
        factory_1: CreatureFactory,
        factory_2: CreatureFactory) -> None:
    print("Testing battle")
    creature_1 = factory_1.create_base()
    creature_2 = factory_2.create_base()
    print(creature_1.describe())
    print("vs.")
    print(creature_2.describe())
    print("fight!")
    print(creature_1.attack())
    print(creature_2.attack())


if __name__ == "__main__":
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()

    test_factory(flame_factory)
    print()
    test_factory(transform_factory)
    print()
    test_battle(flame_factory, transform_factory)
