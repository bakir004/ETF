# Laboratorijska vježba 8, Zadatak 1 — Minimalni dokaz

Cilj:

```pyke
cousins(bruce, jim, 1)
```

Korišteno pravilo:

```pyke
first_cousins
    use cousins($cousin1, $cousin2, 1)
    when
        child_parent($cousin1, $sibling1, $_, $_)
        siblings($sibling1, $sibling2, $_, $_)
        child_parent($cousin2, $sibling2, $_, $_)
```

Za osobe `bruce` i `jim`:

1. `child_parent(bruce, $sibling1, $_, $_)` daje Bruceove roditelje:
   - `thomas`
   - `norma`

2. `siblings($sibling1, $sibling2, $_, $_)` daje braću/sestre Bruceovih roditelja:
   - braća/sestre od `thomas`: `joyce`, `phyllis`
   - braća/sestre od `norma`: `john_w`, `bill`, `chuck_w`

3. `child_parent(jim, $sibling2, $_, $_)` je tačno za:
   - `$sibling2 = bill`

Dakle, Jim je dijete od `bill`, a `bill` je brat od Bruceove majke `norma`.

Zato važi:

```text
Bruce i Jim su prvi rođaci.
```
