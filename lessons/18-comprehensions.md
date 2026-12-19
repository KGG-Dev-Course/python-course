---
title: List and Dictionary Comprehensions
summary: Build new lists and dictionaries in one readable line by transforming and filtering existing ones.
date: 2026-12-20
---

## Why this matters

Many of your loops have the same shape: start with an empty list, loop over something, append a changed value. Cleaning up names, keeping only passing grades. A **comprehension** writes that whole pattern in one line, and you'll see them in almost every Python program.

## The concept, step by step

### From a loop to a list comprehension

Here's a familiar loop that tidies up some names, followed by the same thing as a comprehension:

```python
names = ["  maya", "LEO ", "sam"]

clean = []
for name in names:
    clean.append(name.strip().title())
print(clean)

clean = [name.strip().title() for name in names]
print(clean)
```

Output:

```text
['Maya', 'Leo', 'Sam']
['Maya', 'Leo', 'Sam']
```

Read it as *"take `name.strip().title()` for each `name` in `names`"*. The value you want comes first, then the `for` part, all inside square brackets, which make a new list. The original isn't changed.

### Filtering with if

Add an `if` at the end to keep only some items:

```python
scores = [72, 45, 90, 38, 66]
passed = [score for score in scores if score >= 50]
print(passed)

retakes = [score + 10 for score in scores if score < 50]
print(retakes)
```

Output:

```text
[72, 90, 66]
[55, 48]
```

The second comprehension does both jobs: it keeps only the low scores, then adds 10 bonus points to each.

### Choosing between two values

To keep *every* item but turn each into one of two values, use a one-line if-else called a **conditional expression**: `value_if_true if condition else value_if_false`.

```python
scores = [72, 45, 90]
results = ["pass" if score >= 50 else "fail" for score in scores]
print(results)
```

Output:

```text
['pass', 'fail', 'pass']
```

Notice where each `if` goes. A filtering `if` sits at the **end** and has no `else`. An if-else that picks the value sits at the **front**, before `for`.

### Dictionary comprehensions

Curly braces and a `key: value` pair build a dictionary. They work nicely with `zip()` from lesson 14 and `items()` from lesson 12:

```python
names = ["Maya", "Leo", "Sam"]
scores = [88, 72, 95]
grades = {name: score for name, score in zip(names, scores)}
print(grades)

prices = {"milk": 1.20, "bread": 1.80, "coffee": 6.50}
sale = {item: price / 2 for item, price in prices.items() if price > 1.5}
print(sale)
```

Output:

```text
{'Maya': 88, 'Leo': 72, 'Sam': 95}
{'bread': 0.9, 'coffee': 3.25}
```

The second example halves every price over 1.50 and leaves milk out.

### When to use a regular loop

The value at the front can be any expression, even a call to your own function. But comprehensions are only for *building a new collection*. If the loop needs to print, `break` or do several steps per item, a regular `for` loop is clearer.

## Common mistakes

### Putting if-else in the wrong place

```python
scores = [72, 45, 90]
results = [score if score >= 50 for score in scores]
```

```text
SyntaxError: expected 'else' after 'if' expression
```

An `if` at the front picks a value, so it needs an `else`. To filter, move the `if` to the end. To replace low scores, add an `else`: `[score if score >= 50 else 0 for score in scores]`.

### Forgetting the colon in a dictionary comprehension

```python
names = ["Maya", "Leo"]
lengths = {name for name in names}
print(lengths["Maya"])
```

```text
TypeError: 'set' object is not subscriptable
```

Without `key: value`, curly braces build a set from lesson 13. That's a *set comprehension*: handy, but not a dictionary. Write `{name: len(name) for name in names}`.

### Losing items to duplicate keys

```python
words = ["apple", "melon", "fig"]
by_length = {len(word): word for word in words}
print(by_length)
```

Output:

```text
{5: 'melon', 3: 'fig'}
```

`"apple"` vanished without an error. It shares the key `5` with `"melon"`, and the later one replaces it. Use a key that's unique for each item, such as the word itself.

## Putting it together

A grade report that cleans up names, works out averages and decides who passed:

```python
def average(scores):
    return sum(scores) / len(scores)


def build_report(names, all_scores, pass_mark):
    averages = {
        name: average(scores) for name, scores in zip(names, all_scores)
    }
    results = {
        name: "pass" if avg >= pass_mark else "fail"
        for name, avg in averages.items()
    }
    return averages, results


def main():
    raw_names = ["  maya", "LEO", "sam ", "ana"]
    all_scores = [[88, 92, 79], [55, 48, 61], [40, 52, 38], [70, 75, 81]]
    names = [name.strip().title() for name in raw_names]

    pass_mark = int(input("Pass mark: "))
    averages, results = build_report(names, all_scores, pass_mark)

    for name in names:
        print(f"{name}: {averages[name]:.1f} ({results[name]})")

    passed = [name for name in names if results[name] == "pass"]
    print(f"Passed: {passed}")


if __name__ == "__main__":
    main()
```

Output (after typing 60):

```text
Pass mark: 60
Maya: 86.3 (pass)
Leo: 54.7 (fail)
Sam: 43.3 (fail)
Ana: 75.3 (pass)
Passed: ['Maya', 'Ana']
```

`names` transforms a list, `averages` pairs two lists with `zip()` and calls a function, `results` picks a value with if-else, and `passed` filters. A long comprehension like `results` can be split over several lines inside its brackets. The printing stays a normal `for` loop, because printing isn't building a collection.

## Exercise

Write a script called `price_list.py` that works with a shop's prices.

- Start with a dictionary of at least five items and their prices.
- Use a list comprehension to make a list of the item names in uppercase.
- Use a dictionary comprehension to make a new dictionary with every price reduced by 15%.
- Ask the user for a budget, then use a list comprehension to list the items they can afford.
- Use a conditional expression to label each item `"cheap"` or `"pricey"`, using a limit you choose.
- Print each result.

Hint: `{item: price * 0.85 for item, price in prices.items()}` is a good start. Convert the budget with `float()`.

## Recap

- `[expression for item in items]` builds a new list from an existing collection.
- An `if` at the end filters: only items that pass are kept.
- `a if condition else b` at the front picks one of two values for every item.
- `{key: value for ...}` builds a dictionary. Without the colon, you get a set.
- Use comprehensions to build collections, and a regular loop for anything more involved.

## Code for this lesson

The code for this lesson is in code/18-comprehensions/.
