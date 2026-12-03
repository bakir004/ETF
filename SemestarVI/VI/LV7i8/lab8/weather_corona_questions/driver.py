"""Lab 8, Task 4 driver: weather plus flood/pandemic questions."""

from pyke import knowledge_engine

engine = knowledge_engine.engine(__file__)
WEATHER_LABELS = {"kabanicu": "Kabanicu", "kisobran": "Kišobran", "nista": "Ništa"}
SITUATION_LABELS = {"gumene_cizme": "Gumene čizme", "masku": "Masku", "nista": "Ništa dodatno"}


def test():
    engine.reset()
    engine.activate("weather_rules")

    with engine.prove_goal("weather_rules.ponijeti_vrijeme($sta)") as gen:
        for vars_, _plan in gen:
            print(f"Trebate ponijeti {WEATHER_LABELS[vars_['sta']]}")

    with engine.prove_goal("weather_rules.ponijeti_situacija($sta)") as gen:
        for vars_, _plan in gen:
            print(f"Trebate ponijeti {SITUATION_LABELS[vars_['sta']]}")


if __name__ == "__main__":
    test()
