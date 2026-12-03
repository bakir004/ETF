"""Lab 7, Task 1: forward-chaining family relations exercises."""

from pyke import goal, knowledge_engine

engine = knowledge_engine.engine(__file__)
how_related_goal = goal.compile("family.how_related($person1, $person2, $relationship)")
sibling_goal = goal.compile("family.siblings($person1, $person2, $person2_type, $person1_type)")
grandparent_goal = goal.compile("family.child_parent($person, $grandparent, (grand), $grandparent_type, $_)")


def _activate():
    engine.reset()
    engine.activate("fc_example")


def fc_test(person1="bruce"):
    """Original exercise: print all relations for one person."""
    _activate()
    with how_related_goal.prove(engine, person1=person1) as gen:
        for vars_, _plan in gen:
            print(f"{person1}, {vars_['person2']} are {vars_['relationship']}")


def fc_test_two(person1, person2):
    """Exercise 2: print how two given people are related."""
    _activate()
    with how_related_goal.prove(engine, person1=person1, person2=person2) as gen:
        for vars_, _plan in gen:
            print(f"{person1}, {person2} are {vars_['relationship']}")


def brother_of(person):
    """Exercise 3: people for whom `person` is a brother."""
    _activate()
    with sibling_goal.prove(engine, person1=person, person1_type="brother") as gen:
        for vars_, _plan in gen:
            print(f"{person} is brother of {vars_['person2']}")


def sister_of(person):
    """Exercise 4: people for whom `person` is a sister."""
    _activate()
    with sibling_goal.prove(engine, person1=person, person1_type="sister") as gen:
        for vars_, _plan in gen:
            print(f"{person} is sister of {vars_['person2']}")


def siblings_of(person):
    """Exercise 5: all siblings of `person`."""
    _activate()
    with sibling_goal.prove(engine, person1=person) as gen:
        for vars_, _plan in gen:
            print(f"{person} is {vars_['person1_type']} of {vars_['person2']} ({vars_['person2_type']})")


def are_siblings(person1, person2):
    """Exercise 6: print only if two people are siblings."""
    _activate()
    with sibling_goal.prove(engine, person1=person1, person2=person2) as gen:
        for vars_, _plan in gen:
            print(f"{person1} and {person2} are siblings: {person1} is {vars_['person1_type']}, {person2} is {vars_['person2_type']}")


def grandparents_of(person):
    """Exercise 7: all grandparents of `person`."""
    _activate()
    with grandparent_goal.prove(engine, person=person) as gen:
        for vars_, _plan in gen:
            print(f"{vars_['grandparent']} is {vars_['grandparent_type']} grandparent of {person}")


if __name__ == "__main__":
    print("1) fc_test('bruce')")
    fc_test("bruce")
    print("\n2) fc_test_two('bruce', 'jim')")
    fc_test_two("bruce", "jim")
    print("\n3) brother_of('arthur2')")
    brother_of("arthur2")
    print("\n4) sister_of('helen')")
    sister_of("helen")
    print("\n5) siblings_of('bruce')")
    siblings_of("bruce")
    print("\n6) are_siblings('bruce', 'fred_a')")
    are_siblings("bruce", "fred_a")
    print("\n7) grandparents_of('bruce')")
    grandparents_of("bruce")
