# Implementation choices and assumptions

This file lists the choices I made while implementing Lab 7 and Lab 8, especially where the PDF did not prescribe an exact implementation detail.

## General choices

### Python and PyKE setup

- I used Python `3.7.17` through `pyenv` because PyKE is old and does not work reliably with modern Python versions.
- I created the virtual environment as:

```text
.venv-pyke
```

- I downloaded and installed `pyke3-1.1.1.zip`, matching the version mentioned in the Lab 7 PDF.

### Folder organization

The PDFs do not require a specific folder structure, so I separated the work like this:

```text
lab7/
lab8/
```

This was done so it is clear which files belong to which lab.

---

# Lab 7 choices

## Lab 7 Task 1 — family relations

Folder:

```text
lab7/family_relations/
```

### Choice: reused PyKE's original family example files

The PDF says to modify the driver from the `family_relations` example. Therefore, I copied the original PyKE example files:

```text
family.kfb
fc_example.krb
```

and wrote a new driver:

```text
driver_lab7.py
```

I did not modify the original rules because the existing PyKE example already contains the needed facts and forward-chaining rules for:

- parent/child relations
- siblings
- grandparents
- cousins
- general relationships

### Choice: added separate Python functions for each subtask

Instead of making one large function, I implemented separate functions:

```python
fc_test(person1)
fc_test_two(person1, person2)
brother_of(person)
sister_of(person)
siblings_of(person)
are_siblings(person1, person2)
grandparents_of(person)
```

This makes each PDF requirement easier to demonstrate individually.

### Choice: example names used in `__main__`

The PDF says to pass some names as parameters, but it does not require exact names for every task. I chose names that exist in the PyKE family fact base:

- `bruce`
- `jim`
- `arthur2`
- `helen`
- `fred_a`

These are only demonstration values. The functions can be called with other names from `family.kfb`.

### Choice: Task 6 prints nothing if people are not siblings

This follows the PDF requirement. The function:

```python
are_siblings(person1, person2)
```

only prints a result if PyKE proves that the two people are siblings.

---

## Lab 7 Task 2 — weather expert system with forward chaining

Folder:

```text
lab7/weather_fc/
```

### Choice: names of facts and rules

The PDF suggested facts like:

```pyke
pada_kisa(True)
puse_vjetar(True)
```

I used those same fact names.

For the conclusion, I used:

```pyke
weather.ponijeti(...)
```

because the system answers the question "Šta ponijeti sa sobom?".

### Choice: internal values are lowercase/simple ASCII

Inside the rules I used values such as:

```pyke
kabanicu
kisobran
nista
```

The Python driver maps those to nicer printed labels:

```text
Kabanicu
Kišobran
Ništa
```

This avoids possible encoding issues inside old PyKE rule files.

### Choice: added rule for `pada_kisa(False)` and `puse_vjetar(True)`

The PDF explicitly defines these three rules:

1. If rain and wind: bring raincoat.
2. If rain and no wind: bring umbrella.
3. If no rain and no wind: bring nothing.

But then it asks to test this combination too:

```text
kiša ne pada i vjetar puše
```

The PDF does not clearly say what the result should be for "no rain but windy". I chose:

```text
Trebate ponijeti Ništa
```

Reason: the listed recommendations only depend on rain protection. If there is no rain, the system does not need to recommend raincoat or umbrella.

This extra rule is named:

```pyke
samo_vjetar
```

---

# Lab 8 choices

## Lab 8 Task 1 — written proof for Bruce and Jim

Folder:

```text
lab8/family_relations_proof/
```

### Choice: written explanation instead of code

The task asks to "detaljno prikazati" how the proof is obtained. It does not require a new program.

Therefore, I wrote the explanation in:

```text
README.md
```

The explanation follows the backward-chaining rule from the PDF and describes how PyKE proves that Bruce and Jim are first cousins.

---

## Lab 8 Task 2 — weather system with backward chaining

Folder:

```text
lab8/weather_bc/
```

### Choice: same facts as Lab 7

The PDF asks to rewrite Lab 7 Task 2 using backward chaining. Therefore I kept the same fact names:

```pyke
pada_kisa(True)
puse_vjetar(True)
```

### Choice: same output format as Lab 7

The driver prints:

```text
Trebate ponijeti Kabanicu
Trebate ponijeti Kišobran
Trebate ponijeti Ništa
```

This matches the format requested in Lab 7.

### Choice: also handled "no rain but wind"

For consistency with Lab 7, I also added the same extra case:

```pyke
pada_kisa(False)
puse_vjetar(True)
```

The output is:

```text
Trebate ponijeti Ništa
```

Again, this is an assumption because the PDF asks to test that case but does not define a specific recommendation for it.

---

## Lab 8 Task 3 — weather system with questions

Folder:

```text
lab8/weather_questions/
```

### Choice: no `.kfb` file

The PDF says the hardcoded fact base should not be used. Therefore this version uses only:

```text
questions.kqb
weather_rules.krb
```

There is no `weather.kfb` file in this task.

### Choice: yes/no question type

The questions are defined with:

```pyke
$ans = yn
```

This means PyKE asks the user to enter `y` or `n`.

### Choice: same extra "wind only" case

The rule for no rain but wind is included here too, with output:

```text
Trebate ponijeti Ništa
```

This keeps the behavior consistent across Lab 7 and Lab 8.

---

## Lab 8 Task 4 — weather in time of corona/flood

Folder:

```text
lab8/weather_corona_questions/
```

### Choice: two separate goals

The PDF says the system should print two messages:

1. One message based on rain/wind.
2. One message based on flood/pandemic/neither.

Therefore I created two separate backward-chaining goals:

```pyke
ponijeti_vrijeme($sta)
ponijeti_situacija($sta)
```

The driver proves both goals separately and prints two recommendations.

### Choice: multiple-choice values

The PDF says flood and pandemic are mutually exclusive and should be handled with one multiple-choice question.

I used:

```text
1: poplava
2: pandemija
3: ni jedno ni drugo
```

The rules check the selected numeric answer:

```pyke
questions.vanredna_situacija(1)
questions.vanredna_situacija(2)
questions.vanredna_situacija(3)
```

### Choice: output labels

Internally I used simple values:

```pyke
gumene_cizme
masku
nista
```

The Python driver prints nicer labels:

```text
Gumene čizme
Masku
Ništa dodatno
```

### Choice: if neither flood nor pandemic, print "Ništa dodatno"

The PDF says the second message should depend on whether there is a flood, pandemic, or neither. For the "neither" case, I chose:

```text
Trebate ponijeti Ništa dodatno
```

This makes sure the program still prints the required second message.

---

# Summary of assumptions

The main assumptions not explicitly defined in the PDFs are:

1. For `no rain + wind`, the recommendation is `Ništa`.
2. For Lab 8 Task 4, the "neither flood nor pandemic" recommendation is `Ništa dodatno`.
3. Internal PyKE values use lowercase/simple names, while Python prints user-friendly Bosnian labels.
4. Lab 8 Task 1 is implemented as a written Markdown explanation, not as executable code.
5. Example people used in the drivers were chosen from the existing PyKE `family.kfb` file.
