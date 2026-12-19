---
title: Scope and Return Values
summary: Know which variables a function can see, return early, and send back several values or None.
date: 2026-12-20
---

## Why this matters

Once a program is split into functions, say one to read the weather and one to report on it, each one needs to keep its own variables to itself and hand its result back cleanly. **Scope** decides which variables a function can see, and **return values** decide what it gives back.

## The concept, step by step

### Variables inside a function stay inside

A variable you create inside a function is **local**. It exists only while the function runs, and the rest of your program can't see it. A variable created outside any function is **global**.

```python
city = "Lisbon"


def show_weather():
    city = "Oslo"
    print(f"Inside: {city}")


show_weather()
print(f"Outside: {city}")
```

Output:

```text
Inside: Oslo
Outside: Lisbon
```

These are two different variables that happen to share a name. Setting `city` inside the function creates a new local variable and leaves the global one alone. Parameters are local too.

### Reading global variables

A function can *read* a global variable without doing anything special:

```python
PASS_MARK = 50


def has_passed(score):
    return score >= PASS_MARK


print(has_passed(72))
print(has_passed(38))
```

Output:

```text
True
False
```

Python looks for a local variable first, then outside. The capital letters mark a *constant*, a value you set once and never change. Reading globals is fine. Changing them is where trouble starts, as you'll see below.

### Returning early

As you saw in lesson 15, `return` ends the function straight away, even in the middle of a loop. That makes "find the first match" functions short:

```python
def find_first_expensive(prices, limit):
    for price in prices:
        if price > limit:
            return price
    return None


print(find_first_expensive([1.20, 4.50, 9.90, 12.00], 5))
print(find_first_expensive([1.20, 4.50], 5))
```

Output:

```text
9.9
None
```

This works like `break` from lesson 14, but it also hands back the answer. If the loop finishes without a match, the last line returns `None` to mean "nothing found". To check for that, write `if result is None:`, the usual way to test for `None`.

Returning early is also handy for special cases. An `average()` function can start with `if len(scores) == 0: return 0`, so it never divides by zero. You'll see that in the full example below.

### Returning several values

Separate values with commas and a function returns them all, packed into a tuple. Unpack them just like in lesson 11:

```python
def coldest_and_warmest(temperatures):
    return min(temperatures), max(temperatures)


low, high = coldest_and_warmest([14, 19, 11, 22])
print(f"Low {low}, high {high}")
print(coldest_and_warmest([5, 8]))
```

Output:

```text
Low 11, high 22
(5, 8)
```

## Common mistakes

### Using a local variable outside its function

```python
def cart_total(prices):
    total = sum(prices)
    return total


cart_total([1.2, 1.8])
print(total)
```

```text
NameError: name 'total' is not defined
```

`total` only existed while `cart_total()` was running. The function returned its value, but nothing stored it. Write `total = cart_total([1.2, 1.8])` instead.

### Changing a global variable inside a function

```python
visits = 0


def record_visit():
    visits = visits + 1


record_visit()
```

```text
UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value
```

Because the function assigns to `visits`, Python treats `visits` as local for the *whole* function, so `visits + 1` reads a local that has no value yet. A `global` keyword exists that lets a function change a global, but it makes programs hard to follow. Pass the value in and return the new one instead:

```python
def record_visit(visits):
    return visits + 1


visits = 0
visits = record_visit(visits)
visits = record_visit(visits)
print(visits)
```

Output:

```text
2
```

### Forgetting a return on one path

```python
def shipping_cost(weight):
    if weight <= 2:
        return 4.99
    elif weight <= 10:
        return 9.99


print(shipping_cost(1))
print(shipping_cost(15))
```

Output:

```text
4.99
None
```

A 15 kg parcel matches neither condition, so the function reaches its end without a `return` and gives back `None`. Make sure every path returns something, for example by adding `return 19.99` as the last line.

## Putting it together

A weekly weather summary built from small functions:

```python
FREEZING = 0


def average(temperatures):
    if len(temperatures) == 0:
        return 0
    return sum(temperatures) / len(temperatures)


def coldest_and_warmest(temperatures):
    return min(temperatures), max(temperatures)


def first_frost(week):
    for day, temperature in week.items():
        if temperature < FREEZING:
            return day
    return None


def describe(temperature):
    if temperature < FREEZING:
        return "frost"
    if temperature < 10:
        return "cold"
    return "mild"


def main():
    week = {
        "Mon": 6, "Tue": 2, "Wed": -3, "Thu": -1,
        "Fri": 4, "Sat": 9, "Sun": 12,
    }
    temperatures = week.values()

    low, high = coldest_and_warmest(temperatures)
    print(f"Average: {average(temperatures):.1f} C")
    print(f"Low: {low} C, high: {high} C")

    frost_day = first_frost(week)
    if frost_day is None:
        print("No frost this week")
    else:
        print(f"First frost: {frost_day}")

    day = input("Check a day: ").strip().title()
    if day in week:
        print(f"{day}: {week[day]} C, {describe(week[day])}")
    else:
        print(f"No reading for {day}")


if __name__ == "__main__":
    main()
```

Output (after typing sun):

```text
Average: 4.1 C
Low: -3 C, high: 12 C
First frost: Wed
Check a day: sun
Sun: 12 C, mild
```

Each function uses only its parameters, its own local variables and the `FREEZING` constant. `average()` and `first_frost()` return early, `coldest_and_warmest()` returns two values for `main()` to unpack, and `describe()` returns on every path, so it never gives back `None`.

## Exercise

Write a script called `grade_stats.py` that summarizes test scores.

- Write a function `summarize(scores)` that returns the lowest score, the highest score and the average.
- Write a function `letter_grade(score)` that returns `"A"` for 90 and up, `"B"` for 75 and up, `"C"` for 50 and up, and `"F"` otherwise.
- In `main()`, use a list of at least five scores. Unpack the result of `summarize()`, print it, and print the letter grade for the average.
- Don't print anything inside `summarize()` or `letter_grade()`.

Hint: in `letter_grade()`, check the highest grade first and `return` as soon as one matches. Then you don't need `elif` or `else`.

## Recap

- Variables created inside a function are local and disappear when it finishes.
- A function can read globals, but assigning to a name inside a function makes it local.
- `return` ends a function at once, which is handy for early exits and special cases.
- `return a, b` sends back a tuple you can unpack.
- Make sure every path returns a value, or the caller may get `None`.

## Code for this lesson

The code for this lesson is in code/17-scope-and-return/.
