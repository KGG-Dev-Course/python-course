---
title: Errors and Exceptions
summary: Read tracebacks, catch errors with try and except, and raise your own errors when data is wrong.
date: 2026-12-20
---

## Why this matters

Type `ten` instead of `10` and your programs so far stop dead with a wall of red text. Real programs explain what went wrong and ask again. Lesson 5 promised you'd learn how, and this is the lesson.

## The concept, step by step

### Reading a traceback

When Python hits a problem it can't handle, it raises an **exception** and stops. The message it prints is called a **traceback**:

```python
prices = {"apple": 0.5, "milk": 1.2}
print("Looking up tea...")
print(prices["tea"])
print("Done")
```

Output:

```text
Looking up tea...
Traceback (most recent call last):
  File "shop.py", line 3, in <module>
    print(prices["tea"])
          ~~~~~~^^^^^^^
KeyError: 'tea'
```

(Python shows your file's full path here.) Read a traceback from the bottom up. The last line gives the exception's **type**, `KeyError`, and a message. Above it are the file, the line number and the code that failed. `Done` never printed: the program stopped at line 3.

### Catching an error with try and except

Put the risky code in a `try` block. If it raises the exception named after `except`, Python jumps to the `except` block instead of crashing:

```python
text = "ten"
try:
    age = int(text)
    print(f"Next year you'll be {age + 1}")
except ValueError:
    print(f"'{text}' is not a whole number")
print("The program keeps going")
```

Output:

```text
'ten' is not a whole number
The program keeps going
```

`int("ten")` raises a `ValueError`, so the rest of the `try` block is skipped. With `"10"`, the `except` block would never run.

### Handling different errors

One `try` can have several `except` blocks. Python runs the first one that matches:

```python
scores = {"Maya": [88, 92], "Leo": []}
for name in ["Maya", "Leo", "Sam"]:
    try:
        marks = scores[name]
        average = sum(marks) / len(marks)
        print(f"{name}: {average:.1f}")
    except KeyError:
        print(f"{name}: no record")
    except ZeroDivisionError:
        print(f"{name}: no marks yet")
```

Output:

```text
Maya: 90.0
Leo: no marks yet
Sam: no record
```

Leo's empty list makes the division fail, and Sam has no record at all.

### else and finally

`else` runs only if the `try` block raised nothing. `finally` runs every time, error or not:

```python
text = "4"
try:
    tickets = int(text)
except ValueError:
    print("Please type a whole number")
else:
    print(f"Booking {tickets} tickets")
finally:
    print("Booking screen closed")
```

Output:

```text
Booking 4 tickets
Booking screen closed
```

With `"four"`, you'd get the `except` message instead, but `finally` still runs. `else` keeps the `try` block short.

### Raising your own exceptions

Your functions can use `raise` to reject data that makes no sense:

```python
def set_thermostat(celsius):
    if celsius < 5 or celsius > 30:
        raise ValueError(f"{celsius} is outside the range 5 to 30")
    print(f"Thermostat set to {celsius} C")


try:
    set_thermostat(21)
    set_thermostat(45)
except ValueError as error:
    print(f"Rejected: {error}")
```

Output:

```text
Thermostat set to 21 C
Rejected: 45 is outside the range 5 to 30
```

`as error` stores the exception, so you can print its message. The function only refuses bad data. The code that called it decides what to tell the user.

## Common mistakes

### Catching everything with a bare except

```python
text = "3"
price = 2.5
try:
    quantity = int(text)
    print(f"Total: {quantity * prcie:.2f}")
except:
    print("Please type a whole number")
```

Output:

```text
Please type a whole number
```

The number was fine. The real problem is the typo `prcie`, but `except:` with no type catches *every* exception and hides it. Name the exception: with `except ValueError:`, Python shows the real bug:

```text
NameError: name 'prcie' is not defined. Did you mean: 'price'?
```

### Using a variable the try block never set

```python
try:
    age = int("ten")
except ValueError:
    print("That's not a number")
print(f"Next year you'll be {age + 1}")
```

```text
That's not a number
NameError: name 'age' is not defined
```

`int("ten")` failed, so `age` was never created. Use the result in `else`, or keep asking until the value is valid, as below.

## Putting it together

A bill splitter that never crashes on bad input:

```python
def ask_number(prompt, whole=False):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt)
        try:
            if whole:
                return int(text)
            return float(text)
        except ValueError:
            print(f"'{text}' isn't a valid number. Please try again.")


def split_bill(total, people):
    """Return each person's share of the bill."""
    if people < 1:
        raise ValueError("you need at least one person")
    return total / people


def main():
    total = ask_number("Bill total: ")
    people = ask_number("How many people? ", whole=True)
    try:
        share = split_bill(total, people)
    except ValueError as error:
        print(f"Can't split the bill: {error}")
    else:
        print(f"Each person pays {share:.2f}")
    finally:
        print("Thanks for using the bill splitter!")


if __name__ == "__main__":
    main()
```

Output (after typing eighty, 84.50, 2.5 and 3):

```text
Bill total: eighty
'eighty' isn't a valid number. Please try again.
Bill total: 84.50
How many people? 2.5
'2.5' isn't a valid number. Please try again.
How many people? 3
Each person pays 28.17
Thanks for using the bill splitter!
```

`while True` would loop forever on its own. The `return` ends it, and only runs once the conversion succeeds. A bad value jumps to `except`, and the loop asks again. Try `0` people: `split_bill()` raises a `ValueError`, and `main()` prints `Can't split the bill: you need at least one person`.

## Exercise

Write a script called `safe_shop.py` that looks up prices.

- Store a few items and prices in a dictionary.
- Write a function `order_cost(prices, item, quantity)` that returns price times quantity, and raises a `ValueError` if `quantity` is less than 1.
- In `main()`, ask for an item and a quantity.
- Print a friendly message if the item doesn't exist, the quantity isn't a whole number, or `order_cost()` rejects it. Otherwise print the total.

Hint: one `try` with `except KeyError:` and `except ValueError as error:` covers all three cases. Print the total in `else`.

## Recap

- A traceback ends with the exception type and message. Read it from the bottom up.
- `try` runs risky code, and `except SomeError:` handles that error instead of crashing.
- Name the exception you expect. A bare `except:` hides bugs.
- `else` runs when nothing went wrong, and `finally` runs every time.
- `raise ValueError("message")` lets your own functions reject bad data.

## Code for this lesson

The code for this lesson is in code/19-errors-and-exceptions/.
