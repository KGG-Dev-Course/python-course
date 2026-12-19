---
title: Modules and Imports
summary: Split a program across files, import your own modules and Python's, and see why the __name__ guard exists.
date: 2026-12-20
---

## Why this matters

Your programs are getting longer, and some functions, like a price formatter, would be handy in more than one script. Copying them means fixing every bug twice. A **module** lets you write a function once in its own file and use it anywhere. It's also how you reach the ready-made tools that ship with Python.

## The concept, step by step

### Importing a module

A module is just a `.py` file full of code. Python comes with hundreds of them, called the **standard library**. `import` loads one so you can use it:

```python
import statistics

scores = [88, 72, 95, 64]
print(statistics.mean(scores))
print(statistics.median(scores))
```

Output:

```text
79.75
80.0
```

After `import statistics`, you reach everything inside the module with a dot: `statistics.mean` means "the `mean` function from the `statistics` module". Writing just `mean(...)` gives a `NameError`. Put imports at the top of the file.

### from ... import and as

`from` brings a name straight into your file, so you can skip the module name. `as` gives a module a nickname:

```python
from statistics import mean, median
import statistics as stats

temps = [18, 21, 19, 24]
print(mean(temps))
print(median(temps))
print(stats.mean(temps))
```

Output:

```text
20.5
20.0
20.5
```

All three call the same functions. Plain `import statistics` is clearest in bigger programs, because every call shows where it came from.

### Writing your own module

Any `.py` file you write is a module too. Save these two files in the same folder:

```python
# pricing.py
TAX_RATE = 0.2


def add_tax(price):
    return price * (1 + TAX_RATE)
```

```python
# shop.py
import pricing

print(pricing.TAX_RATE)
print(pricing.add_tax(10))
```

Run the one that does the work:

```bash
python shop.py
```

Output:

```text
0.2
12.0
```

The module's name is the filename without `.py`. Python looks for it first in the folder of the script you ran, then in the standard library. You may notice a new `__pycache__` folder. That's Python saving a faster copy of `pricing.py`, and it's safe to delete.

### What `__name__` means

Since lesson 15, every script has ended with `if __name__ == "__main__":`. Here's why. Every module gets a variable called `__name__`. In the file you run, it's `"__main__"`. In an imported file, it's the module's name:

```python
# pricing.py
print(f"pricing.py says: my __name__ is {__name__}")
```

```python
# shop.py
import pricing

print(f"shop.py says: my __name__ is {__name__}")
```

Output of `python shop.py`:

```text
pricing.py says: my __name__ is pricing
shop.py says: my __name__ is __main__
```

Output of `python pricing.py`:

```text
pricing.py says: my __name__ is __main__
```

Importing `pricing` ran its code. Importing runs a module's top-level code once, from top to bottom. So the guard means "only do this when I'm the program being run, not when I'm imported". With it, any script you write can also be a module: other files can import its functions without starting the program.

## Common mistakes

### Naming your file after a module

You save a practice file as `statistics.py`:

```python
# statistics.py
import statistics

print(statistics.mean([88, 72, 95]))
```

```text
AttributeError: module 'statistics' has no attribute 'mean'
```

Python searches your folder first, so `import statistics` finds your own file instead of the real module. Python 3.13 and newer add a hint suggesting you rename the file. Call it something like `stats_practice.py`. Watch out for names like `random.py` and `math.py` too.

### Test code that runs on import

A quick test left at the bottom of `pricing.py`, with no guard:

```python
# pricing.py
TAX_RATE = 0.2


def add_tax(price):
    return price * (1 + TAX_RATE)


print(add_tax(10))  # quick test
```

```python
# shop.py
import pricing

print(f"Eggs with tax: {pricing.add_tax(2.5)}")
```

Output of `python shop.py`:

```text
12.0
Eggs with tax: 3.0
```

That stray `12.0` comes from the import. Move the test under `if __name__ == "__main__":` and it only runs when you start `pricing.py` yourself.

### Importing something Python can't find

```python
import pricng
```

```text
ModuleNotFoundError: No module named 'pricng'
```

Check the spelling, and make sure the file is in the same folder as the script you run. Packages that don't come with Python, like `requests`, give the same error until you install them. We'll cover that in lesson 23.

## Putting it together

A shop receipt split into two files. `pricing.py` holds the reusable helpers, with its own quick checks behind a guard:

```python
TAX_RATE = 0.2


def add_tax(price):
    return price * (1 + TAX_RATE)


def format_price(amount):
    return f"{amount:.2f}"


def basket_total(prices):
    return add_tax(sum(prices))


if __name__ == "__main__":
    # Quick checks that only run when you start this file directly
    print("Testing pricing.py")
    print(format_price(add_tax(10)))
    print(format_price(basket_total([1.5, 2.5])))
```

`shop.py` imports it, along with `mean` from the standard library:

```python
from statistics import mean

import pricing
from pricing import format_price


def print_receipt(basket):
    print("Receipt")
    for item, price in basket.items():
        print(f"  {item}: {format_price(price)}")

    prices = list(basket.values())
    print(f"Average item: {format_price(mean(prices))}")
    print(f"Tax rate: {pricing.TAX_RATE * 100:.0f}%")
    print(f"Total with tax: {format_price(pricing.basket_total(prices))}")


def main():
    basket = {"milk": 1.2, "bread": 1.8, "eggs": 2.5, "apples": 2.9}
    print_receipt(basket)


if __name__ == "__main__":
    main()
```

Output of `python shop.py`:

```text
Receipt
  milk: 1.20
  bread: 1.80
  eggs: 2.50
  apples: 2.90
Average item: 2.10
Tax rate: 20%
Total with tax: 10.08
```

Output of `python pricing.py`:

```text
Testing pricing.py
12.00
4.80
```

The guard keeps the test lines off the receipt. Notice the import order too: standard library first, then your own modules.

## Exercise

Turn a grade calculator into a module and a script.

- Create `grades.py` with a function `letter(score)` that returns `"A"` for 90 and above, `"B"` for 80 and above, `"C"` for 70 and above and `"F"` otherwise.
- At the bottom of `grades.py`, add a guard with a few quick test prints.
- Create `report.py` in the same folder. It imports `grades`, stores a dictionary of student names and scores, and prints each student's score and letter.
- Run both files. The test prints should only appear when you run `grades.py`.

Hint: start `report.py` with `import grades` and call `grades.letter(score)`.

## Recap

- A module is a `.py` file. `import name` loads it, and `name.thing` uses what's inside.
- `from module import thing` brings a name in directly, and `as` gives a nickname.
- Importing runs a module's top-level code once.
- `__name__` is `"__main__"` only in the file you run, so the guard stops code running on import.
- Don't name your files after modules you want to import.

## Code for this lesson

The code for this lesson is in code/21-modules-and-imports/.
