from ex3 import TransformCreatureFactory
from ex3.creature import TransformCapability


if __name__ == "__main__":
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()

    for description, creature in [
        (" base:", factory.create_base()),
        (" evolved:", factory.create_evolved())
    ]:
        print(description)
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
