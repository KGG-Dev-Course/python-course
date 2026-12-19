---
title: "The Standard Library Tour: datetime, random, math, pathlib"
summary: Round and measure with math, pick at random, count days with datetime and handle files with pathlib.
date: 2026-12-20
---

## Why this matters

Countdowns, dice games, prize draws and file organisers all need dates, chance, maths or files. You don't have to write that yourself. Python's **standard library** comes with modules for all of it, ready to import with nothing to install. Here are four you'll use all the time.

## The concept, step by step

### math: rounding up, roots and pi

The `math` module adds functions that the plain operators from lesson 3 don't cover:

```python
import math

eggs_needed = 20
print(math.ceil(eggs_needed / 6))
print(math.floor(7.9))
print(math.sqrt(144))
radius = 15  # cm
print(f"Pizza area: {math.pi * radius ** 2:.1f} sq cm")
```

Output:

```text
4
7
12.0
Pizza area: 706.9 sq cm
```

`math.ceil()` always rounds **up**, so twenty eggs need 4 boxes of six. `math.floor()` always rounds **down**. `math.sqrt()` gives a square root, and `math.pi` is pi.

### random: dice, choices and shuffles

`random` picks things by chance, so every run is different. `random.seed()` fixes the starting point, so the results repeat each time, which is handy for testing and for following along:

```python
import random

random.seed(42)
print(random.randint(1, 6))
print(random.choice(["pizza", "tacos", "curry"]))
players = ["Maya", "Leo", "Sam", "Ana"]
random.shuffle(players)
print(players)
```

Output:

```text
6
pizza
['Ana', 'Leo', 'Sam', 'Maya']
```

`randint(1, 6)` gives a whole number from 1 to 6, both ends included, unlike `range()`. `choice()` picks one item from a list, and `shuffle()` mixes a list in place. With `seed(42)` you'll see exactly these results. Without it, they change every run.

### datetime: today's date

The `datetime` module's `date` type holds a year, month and day:

```python
from datetime import date

today = date.today()
print(today)
```

Output (your date will differ):

```text
2026-12-20
```

`date.today()` reads your computer's clock, so you'll see the day you run it. If you need the time too, `datetime.now()` from the same module adds hours, minutes and seconds.

### datetime: counting days

`date(year, month, day)` makes any date, and fixed dates give the same output every time:

```python
from datetime import date, timedelta

today = date(2026, 12, 20)
new_year = date(2027, 1, 1)
wait = new_year - today
print(wait.days)
print(today + timedelta(days=30))
print(new_year.strftime("%A %d %B %Y"))
```

Output:

```text
12
2027-01-19
Friday 01 January 2027
```

Subtracting two dates gives a **timedelta**, a length of time, and its `.days` is a plain number. Adding `timedelta(days=30)` moves a date forward 30 days, even into a new year. `strftime()` formats a date as text: `%A` is the weekday, `%d` the day, `%B` the month and `%Y` the year.

### pathlib: working with files

In lesson 20 you opened files with `open()`. `pathlib` gives you a `Path` object instead:

```python
from pathlib import Path

notes = Path("notes.txt")
notes.write_text("Buy milk\nCall Leo\n")
print(notes.exists())
print(notes.name, notes.stem, notes.suffix)
print(notes.read_text().strip())
```

Output:

```text
True
notes.txt notes .txt
Buy milk
Call Leo
```

`write_text()` and `read_text()` handle a whole file in one line, opening and closing it for you. `exists()` checks the file is there, and `name`, `stem` and `suffix` split up the filename. To point inside a folder, join parts with `/`: `Path("reports") / "december.txt"`. Python uses the right separator for your system.

## Common mistakes

### Calling the module instead of the type

```python
import datetime

party = datetime(2026, 12, 24)
```

```text
TypeError: 'module' object is not callable. Did you mean: 'datetime.datetime(...)'?
```

The module and a type inside it are both called `datetime`, which trips up everyone. `import datetime` gives you the module. Use `from datetime import date`, then `date(2026, 12, 24)`.

### Saving the result of shuffle()

```python
import random

players = ["Maya", "Leo", "Sam", "Ana"]
players = random.shuffle(players)
print(players)
```

Output:

```text
None
```

Like `sort()`, `shuffle()` changes the list itself and returns `None`, so your list is gone. Call `random.shuffle(players)` on its own line.

## Putting it together

A Secret Santa planner. It works out dates and a budget, draws names, and saves the pairs to a file so they stay secret:

```python
import math
import random
from datetime import date, timedelta
from pathlib import Path


def draw_names(names):
    # Shuffle a copy, then each person buys for the next one in the circle
    order = names.copy()
    random.shuffle(order)
    pairs = []
    for i, giver in enumerate(order):
        receiver = order[(i + 1) % len(order)]
        pairs.append((giver, receiver))
    return pairs


def main():
    random.seed(2026)  # same draw every run; delete this line for a real draw
    names = ["Maya", "Leo", "Sam", "Ana", "Kai", "Zoe"]
    pot = 50  # money collected for gifts
    today = date(2026, 12, 20)
    party = date(2026, 12, 24)

    days_left = (party - today).days
    shop_by = party - timedelta(days=2)
    budget = math.floor(pot / len(names))

    print(f"Party: {party.strftime('%A %d %B')} ({days_left} days to go)")
    print(f"Buy your gift by {shop_by.strftime('%A %d %B')}")
    print(f"Budget per gift: {budget}")

    text = ""
    for giver, receiver in draw_names(names):
        text += f"{giver} buys for {receiver}\n"
    path = Path("secret_santa.txt")
    path.write_text(text)
    print(f"Names drawn and saved to {path.name}")


if __name__ == "__main__":
    main()
```

Output:

```text
Party: Thursday 24 December (4 days to go)
Buy your gift by Tuesday 22 December
Budget per gift: 8
Names drawn and saved to secret_santa.txt
```

And `secret_santa.txt` contains:

```text
Kai buys for Leo
Leo buys for Ana
Ana buys for Zoe
Zoe buys for Sam
Sam buys for Maya
Maya buys for Kai
```

The `%` in `(i + 1) % len(order)` wraps the last person round to the first, so everyone gives and receives once and nobody draws themselves. `math.floor()` rounds the budget down so the pot never runs short. The fixed dates and seed make your output match this one. For a real party, use `date.today()` and delete the `seed` line.

## Exercise

Write a script called `dice_game.py` that plays a quick dice game.

- Ask the player for their name.
- Roll two dice for the player and two for the computer, and print each total.
- Print who wins, or that it's a draw.
- Add a line to `scores.txt` with today's date, the name and both totals, like `2026-12-20 Maya 9 vs 7`. Keep any old lines.

Hint: `random.randint(1, 6)` rolls one die. If `path.exists()`, read the old text first, add your new line and write it all back.

## Recap

- The standard library comes with Python, so there's nothing to install.
- `math` rounds up and down, and gives you `sqrt` and `pi`.
- `random` rolls, picks and shuffles. `random.seed()` makes results repeatable.
- `datetime` makes dates, subtracts them into a timedelta and formats them with `strftime()`.
- `pathlib.Path` reads, writes and checks files.

## Code for this lesson

The code for this lesson is in code/22-standard-library/.
