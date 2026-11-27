from ex3 import FlameFactory, TransformCreatureFactory
from ex3.factory import CreatureFactory
from ex4 import AggressiveStrategy, NormalStrategy, BattleStrategy


def battle(
        opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i+1, len(opponents)):
            factory_1, strategy_1 = opponents[i]
            factory_2, strategy_2 = opponents[j]

            creature_1 = factory_1.create_base()
            creature_2 = factory_2.create_base()

            print("\n* Battle *")
            print(creature_1.describe())
            print(" vs. ")
            print(creature_2.describe())
            print(" now fight!")

            try:
                strategy_1.act(creature_1)
                strategy_2.act(creature_2)
            except ValueError as e:
                print(f"Battle error, aborting torunament: {e}")
            return


if __name__ == "__main__":
    flame_factory = FlameFactory()
    tranform_factory = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Torunament 0 (basic)")
    print("[ (Flameling+Normal), (Shiftling+Aggressive) ]")
    battle([
        (flame_factory, normal),
        (tranform_factory, aggressive)
    ])
    print("\nTournament 1 (error)")
    print("[ (Shiftling+Aggressive), (Flameling+Normal) ]")
    battle([
        (tranform_factory, aggressive),
        (flame_factory, aggressive)
    ])
