"""Smoke test for PyKE under Python 3.7."""

import sys
from pyke import knowledge_engine


def main():
    print("Python:", sys.version.split()[0])

    # Loads/compiles .kfb and .krb files from this directory.
    engine = knowledge_engine.engine(__file__)
    engine.reset()
    engine.activate("relations")

    results = []
    with engine.prove_goal(
        "relations.child_parent(bruce, $parent, $kind, $child_gender)"
    ) as gen:
        for vars_, _plan in gen:
            results.append((vars_["parent"], vars_["kind"], vars_["child_gender"]))

    print("Results for bruce:", results)

    expected = {("thomas", "father", "son"), ("martha", "mother", "son")}
    if set(results) != expected:
        raise SystemExit("PyKE test failed")

    print("PyKE OK")


if __name__ == "__main__":
    main()
