---
title: "Function Arguments: defaults, keyword args, *args, **kwargs"
summary: Give parameters default values, pass arguments by name, and accept any number of them with *args and **kwargs.
date: 2026-12-20
---

## Why this matters

In lesson 15 every call had to pass exactly the right arguments in exactly the right order. Real functions are friendlier. A coffee order has sensible defaults, a shopping total should work for any number of items, and a sign-up form may carry extra details. Python's argument tools let one function handle all of these.

## The concept, step by step

### Default values

Give a parameter a value in the definition, and that value is used whenever the caller leaves it out:

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")


greet("Maya")
greet("Leo", "Good morning")
```

Output:

```text
Hello, Maya!
Good morning, Leo!
```

`name` is still required, but `greeting` is now optional. You've already used defaults in built-in functions: `round(4.567)` rounds to a whole number unless you pass a second argument, and `get(key)` returns `None` unless you pass a default.

### Keyword arguments

Instead of relying on position, you can name the parameter when you call the function:

```python
def make_coffee(size="medium", milk="regular", sugar=0):
    print(f"{size} coffee, {milk} milk, {sugar} sugar")


make_coffee()
make_coffee(sugar=2)
make_coffee(milk="oat", size="small")
make_coffee("large", milk="soy")
```

Output:

```text
medium coffee, regular milk, 0 sugar
medium coffee, regular milk, 2 sugar
small coffee, oat milk, 0 sugar
large coffee, soy milk, 0 sugar
```

Keyword arguments let you skip straight to the one you want to change, like `sugar=2`, and their order doesn't matter. They also make calls easier to read. You met one in lesson 14: `start=1` in `enumerate(fruits, start=1)`.

You can mix both styles, as in the last call, as long as positional arguments come first.

### *args: any number of arguments

Put a `*` in front of a parameter and it collects every extra positional argument into a tuple:

```python
def total(*prices):
    print(prices)
    return sum(prices)


print(total(1.2, 1.8, 2.5))
print(total(4))
print(total())
```

Output:

```text
(1.2, 1.8, 2.5)
5.5
(4,)
4
()
0
```

The name `args` is just a convention, and `prices` reads better here. Inside the function it's an ordinary tuple, so you can loop over it, use `len()` or pass it to `sum()`.

### **kwargs: any number of keyword arguments

Two stars collect any extra keyword arguments into a dictionary:

```python
def make_profile(name, **details):
    print(f"Profile for {name}")
    for key, value in details.items():
        print(f"  {key}: {value}")


make_profile("Maya", age=12, city="Lisbon")
make_profile("Leo")
```

Output:

```text
Profile for Maya
  age: 12
  city: Lisbon
Profile for Leo
```

Each keyword becomes a key, so you use `details` like any dictionary from lesson 12. When it's empty, the loop simply does nothing.

If you combine them, the order in the definition is always: normal parameters, parameters with defaults, `*args`, then `**kwargs`.

## Common mistakes

### Putting a default before a required parameter

```python
def greet(greeting="Hello", name):
    print(f"{greeting}, {name}!")
```

```text
SyntaxError: parameter without a default follows parameter with a default
```

Python wouldn't know whether `greet("Maya")` meant the greeting or the name. Required parameters come first: `def greet(name, greeting="Hello"):`.

### Putting a positional argument after a keyword one

```python
make_coffee(size="large", "oat")
```

```text
SyntaxError: positional argument follows keyword argument
```

Once you start naming arguments, name the rest too: `make_coffee(size="large", milk="oat")`.

### Passing a list to *args

```python
def total(*prices):
    return sum(prices)


basket = [1.2, 1.8, 2.5]
print(total(basket))
```

```text
TypeError: unsupported operand type(s) for +: 'int' and 'list'
```

The whole list arrives as *one* argument, so `prices` is a tuple holding a list, and `sum()` can't add a list. Put a star in the call to spread the list out into separate arguments: `total(*basket)` prints `5.5`.

### Using a list as a default value

```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket


print(add_item("milk"))
print(add_item("eggs"))
```

Output:

```text
['milk']
['milk', 'eggs']
```

The default list is created only once, when the function is defined, so every call shares it. Use `None` as the default and make a fresh list inside:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

`is None` checks whether a value is exactly `None`. Now each call starts with an empty list.

## Putting it together

A coffee shop order that uses every kind of argument:

```python
def drink_price(size="medium", extra_shot=False):
    """Return the price of one coffee."""
    prices = {"small": 2.5, "medium": 3.0, "large": 3.5}
    price = prices[size]
    if extra_shot:
        price += 0.5
    return price


def order_total(*prices):
    """Add up any number of prices."""
    return sum(prices)


def print_ticket(customer, total, **notes):
    """Print the order total, then any notes for the barista."""
    print(f"Order for {customer}: {total:.2f}")
    for label, value in notes.items():
        print(f"  {label}: {value}")


def main():
    latte = drink_price()
    flat_white = drink_price("small", extra_shot=True)
    cold_brew = drink_price(size="large")
    print(f"Latte: {latte:.2f}")
    print(f"Flat white: {flat_white:.2f}")
    print(f"Cold brew: {cold_brew:.2f}")

    total = order_total(latte, flat_white, cold_brew)
    name = input("Name for the order: ").strip().title()
    print_ticket(name, total, milk="oat", table=4)


if __name__ == "__main__":
    main()
```

Output (after typing maya):

```text
Latte: 3.00
Flat white: 3.00
Cold brew: 3.50
Name for the order: maya
Order for Maya: 9.50
  milk: oat
  table: 4
```

`drink_price()` uses its defaults, a mix of positional and keyword arguments, and a keyword on its own. `order_total()` would work just as well with one drink or ten. `print_ticket()` accepts any notes you like, so adding `sugar=1` to the call needs no change to the function.

## Exercise

Write a script called `trip_cost.py` that estimates the cost of a road trip.

- Write `fuel_cost(distance, litres_per_100km=6, price_per_litre=1.8)` that returns the fuel cost.
- Write `print_budget(destination, **costs)` that prints each cost by name and then the total.
- In `main()`, ask for a destination and a distance in km.
- Call `fuel_cost()` once with the defaults and once with a keyword argument for a thirstier car.
- Pass a fuel cost plus at least two other costs, such as `food=40`, to `print_budget()`.

Hint: the fuel cost is `distance / 100 * litres_per_100km * price_per_litre`. Inside `print_budget()`, `sum(costs.values())` adds up every cost.

## Recap

- `def greet(name, greeting="Hello"):` gives a parameter a default, which makes it optional.
- Keyword arguments like `sugar=2` pick a parameter by name, in any order, after any positional ones.
- `*args` collects extra positional arguments into a tuple, and `*my_list` in a call spreads a list out.
- `**kwargs` collects extra keyword arguments into a dictionary.
- Never use a list as a default value. Use `None` and create the list inside.

## Code for this lesson

The code for this lesson is in code/16-function-arguments/.
