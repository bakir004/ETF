"""Lab 8, Task 3 driver: weather expert system with questions."""

from pyke import knowledge_engine

engine = knowledge_engine.engine(__file__)
LABELS = {"kabanicu": "Kabanicu", "kisobran": "Kišobran", "nista": "Ništa"}


def test():
    engine.reset()
    engine.activate("weather_rules")
    found = False
    with engine.prove_goal("weather_rules.ponijeti($sta)") as gen:
        for vars_, _plan in gen:
            found = True
            print(f"Trebate ponijeti {LABELS[vars_['sta']]}")
    if not found:
        print("Nema preporuke za ovu kombinaciju odgovora.")


if __name__ == "__main__":
    test()
