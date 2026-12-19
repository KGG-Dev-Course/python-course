---
title: Functions
summary: Write your own functions with def, give them inputs with parameters and send results back with return.
date: 2026-12-20
---

## Why this matters

Your scripts are getting longer, and you've probably copied the same lines more than once. A **function** gives a block of code a name, so you can run it whenever you need it. Every real program, from a game to a web app, is built from small functions like the ones you'll write today.

## The concept, step by step

### Defining and calling a function

You've been calling functions since lesson 1: `print()`, `len()` and `input()` are built into Python. To make your own, write `def`, a name, brackets and a colon. The indented lines below form the function's **body**:

```python
def show_menu():
    print("1. Coffee")
    print("2. Tea")


show_menu()
print("Pick a drink")
show_menu()
```

Output:

```text
1. Coffee
2. Tea
Pick a drink
1. Coffee
2. Tea
```

The `def` block only *defines* the function. Nothing in the body runs until you **call** it by writing its name followed by brackets. You wrote the menu once and printed it twice. Names follow the same snake_case rules as variables, and starting with a verb, like `show_menu`, says what the function does.

### Parameters: giving a function information

Names inside the brackets let a function work with data you hand it:

```python
def show_score(player, points):
    print(f"{player} scored {points} points")


show_score("Ana", 42)
show_score(17, "Kai")
```

Output:

```text
Ana scored 42 points
17 scored Kai points
```

`player` and `points` are **parameters**: variables that get their values each time the function is called. The values you pass in, like `"Ana"` and `42`, are **arguments**.

Arguments are matched to parameters in order, so swapping them gives a silly result instead of an error. Lesson 16 shows how to pass arguments by name.

### Returning a value with return

Often you want a result back that the rest of your program can use. `return` sends a value back to wherever the function was called:

```python
def add_tax(price):
    return price * 1.2


total = add_tax(10)
print(total)
print(add_tax(5) + add_tax(2.5))
```

Output:

```text
12.0
9.0
```

The call `add_tax(10)` is replaced by the value it returns, so you can store it, print it or calculate with it, just like the result of `len(fruits)`. `return` also ends the function straight away, so any lines after it never run. A function without a `return` gives back `None`, the "nothing" value you met with `sort()` in lesson 10. Lesson 17 looks at return values and where a function's variables live in more detail.

### A main() function and the __name__ guard

From now on, this course's scripts put their top-level steps in a function called `main()` and start it with two special lines:

```python
def main():
    """Open the shop and greet the customer."""
    print("Opening the shop")


if __name__ == "__main__":
    main()
```

Output:

```text
Opening the shop
```

The text in three double quotes is a **docstring**, an optional note at the top of a function's body that says what it does.

`__name__` is a variable Python sets for you. When you run the file directly, it holds `"__main__"`, so `main()` runs. When another file imports this one, nothing starts by itself. We'll cover imports in lesson 21.

## Common mistakes

### Calling a function before defining it

```python
greet("Maya")


def greet(name):
    print(f"Hello, {name}!")
```

```text
NameError: name 'greet' is not defined
```

Python reads your file from top to bottom, so on line 1 `greet` doesn't exist yet. Define functions first, then call them, ideally from `main()`.

### Leaving out an argument

```python
def greet(name):
    print(f"Hello, {name}!")


greet()
```

```text
TypeError: greet() missing 1 required positional argument: 'name'
```

The function has one parameter, so every call must pass one argument: `greet("Maya")`.

### Printing instead of returning

```python
def add_tax(price):
    print(price * 1.2)


total = add_tax(10) + 5
```

```text
12.0
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

The function shows `12.0` but gives nothing back, so the call becomes `None`, and `None + 5` fails. If you need the result, `return` it.

## Putting it together

A shopping receipt built from small functions, each doing one job:

```python
def line_total(price, quantity):
    """Return the cost of one line on the receipt."""
    return price * quantity


def add_tax(amount, rate):
    """Return the amount with tax added. A rate of 0.08 means 8%."""
    return amount * (1 + rate)


def print_lines(basket):
    """Print one line per item and return the subtotal."""
    subtotal = 0
    for item, price, quantity in basket:
        cost = line_total(price, quantity)
        print(f"{quantity} x {item}: {cost:.2f}")
        subtotal += cost
    return subtotal


def main():
    # Each line in the basket is (item, price, quantity)
    basket = [("milk", 1.2, 2), ("bread", 1.8, 1), ("eggs", 2.5, 3)]

    subtotal = print_lines(basket)
    total = add_tax(subtotal, 0.08)
    print(f"Subtotal: {subtotal:.2f}")
    print(f"Total with tax: {total:.2f}")
    people = int(input("Split between how many people? "))
    print(f"Each person pays {total / people:.2f}")


if __name__ == "__main__":
    main()
```

Output (after typing 3):

```text
2 x milk: 2.40
1 x bread: 1.80
3 x eggs: 7.50
Subtotal: 11.70
Total with tax: 12.64
Split between how many people? 3
Each person pays 4.21
```

Functions can call other functions: `print_lines()` uses `line_total()` for every item. Each one is short enough to understand at a glance, and if the tax rules change, you only fix `add_tax()`.

## Exercise

Write a script called `temperature.py` that converts temperatures.

- Write a function `celsius_to_fahrenheit(celsius)` that returns the converted value.
- Write a function `fahrenheit_to_celsius(fahrenheit)` that does the opposite.
- In `main()`, ask for a number and a unit (`C` or `F`), convert it and print the result to one decimal place.
- Start the program with an `if __name__ == "__main__":` guard.

Hint: the formulas are `celsius * 9 / 5 + 32` and `(fahrenheit - 32) * 5 / 9`. Let the converters `return` numbers and `main()` do the printing.

## Recap

- `def name(parameters):` defines a function, and `name(arguments)` calls it.
- Parameters are the names in the definition. Arguments are the values you pass in.
- `return` sends a value back to the caller. Without it, a function returns `None`.
- Define functions before you call them, and use a docstring to say what each one does.
- Put your program's steps in `main()` and start it with `if __name__ == "__main__":`.

## Code for this lesson

The code for this lesson is in code/15-functions/.
