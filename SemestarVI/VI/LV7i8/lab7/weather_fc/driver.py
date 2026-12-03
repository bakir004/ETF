"""Lab 7, Task 2 driver: forward chaining."""

from pyke import goal, knowledge_engine

engine = knowledge_engine.engine(__file__)
ponijeti_goal = goal.compile("weather.ponijeti($sta)")
LABELS = {"kabanicu": "Kabanicu", "kisobran": "Kišobran", "nista": "Ništa"}


def test():
    engine.reset()
    engine.activate("weather_rules")
    found = False
    with ponijeti_goal.prove(engine) as gen:
        for vars_, _plan in gen:
            found = True
            print(f"Trebate ponijeti {LABELS[vars_['sta']]}")
    if not found:
        print("Nema preporuke za ovu kombinaciju činjenica.")


if __name__ == "__main__":
    test()
