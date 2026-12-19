---
title: Classes and Objects
summary: Define your own classes with __init__, attributes and methods, then create and use as many objects as you need.
date: 2026-12-20
---

## Why this matters

So far you've kept related data in dictionaries and written separate functions to work on it. As programs grow, that gets messy. A **class** bundles data and the functions that use it into a new type of your own, like a `Book` that knows its title and how far you've read. Games, web apps and most libraries are built this way.

## The concept, step by step

### A class is a blueprint

A class describes a kind of thing. An **object** is one actual thing built from it:

```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


book = Book("Matilda", "Roald Dahl")
print(book.title)
print(book.author)
```

Output:

```text
Matilda
Roald Dahl
```

- `class Book:` starts the class. Class names use CapitalisedWords instead of snake_case.
- `__init__` is a special function that runs automatically each time you create a `Book`, to set it up.
- `Book("Matilda", "Roald Dahl")` creates an object and passes those values to `__init__`.

### self and attributes

You passed two values, but `__init__` has three parameters. Python fills in the first one, `self`, for you: it's the object being created. So `self.title = title` means "store the title on this book". Values stored like this are called **attributes**. They're like variables that belong to the object, and they don't all have to come from the caller:

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        self.pages_read = 0


book = Book("Holes", 272)
print(book.pages_read)
book.pages_read = 50
book.pages_read += 30
print(f"{book.title}: {book.pages_read} of {book.pages} pages")
```

Output:

```text
0
Holes: 80 of 272 pages
```

Every new book starts with `pages_read` at `0`, and you can change it like any variable. The name `self` is only a convention, but everyone uses it.

### Methods: functions that belong to an object

A **method** is a function defined inside a class. Its first parameter is always `self`, which gives it the object's attributes:

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        self.pages_read = 0

    def read(self, pages):
        self.pages_read += pages

    def pages_left(self):
        return self.pages - self.pages_read


book = Book("Holes", 272)
book.read(40)
book.read(25)
print(book.pages_read)
print(book.pages_left())
```

Output:

```text
65
207
```

Call a method with a dot and brackets, like `book.read(40)`. Python passes `book` as `self` automatically, so you only pass the rest. `read()` changes the object, and `pages_left()` returns a value.

### Many objects from one class

Each object keeps its own attributes. Using the same `Book` class:

```python
hobbit = Book("The Hobbit", 310)
matilda = Book("Matilda", 240)
hobbit.read(100)
print(hobbit.pages_read, matilda.pages_read)

shelf = [hobbit, matilda, Book("Holes", 272)]
for book in shelf:
    print(f"{book.title}: {book.pages} pages")
```

Output:

```text
100 0
The Hobbit: 310 pages
Matilda: 240 pages
Holes: 272 pages
```

Reading *The Hobbit* didn't touch *Matilda*. Objects fit anywhere other values do, so a list of them is normal to loop over. Classes can also build on other classes, which we'll cover in lesson 25.

## Common mistakes

### Forgetting self in a method

```python
class Book:
    def __init__(self, title):
        self.title = title

    def describe():
        return f"A book called {self.title}"


book = Book("Holes")
print(book.describe())
```

```text
TypeError: Book.describe() takes 0 positional arguments but 1 was given
```

You didn't pass anything, so this looks confusing. But Python always passes the object as the first argument, and `describe()` had nowhere to put it. Every method needs `self` first: `def describe(self):`.

### Forgetting self. when storing an attribute

```python
class Book:
    def __init__(self, title):
        title = title


book = Book("Holes")
print(book.title)
```

```text
AttributeError: 'Book' object has no attribute 'title'
```

`title = title` only creates a local variable, which disappears when `__init__` finishes (remember scope from lesson 17). Write `self.title = title` to store it on the object.

### Forgetting the brackets on a method call

With the fixed `describe(self)` from above:

```python
book = Book("Holes")
print(book.describe)
```

Output:

```text
<bound method Book.describe of <__main__.Book object at 0x000001BC6C258EC0>>
```

Without brackets you get the method itself, not its result (the address changes every run). Call it with `book.describe()`.

## Putting it together

A reading tracker that keeps a shelf of books and reports your progress:

```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.pages_read = 0

    def read(self, pages):
        # min() keeps the smaller number, so we never go past the last page
        self.pages_read = min(self.pages_read + pages, self.pages)

    def progress(self):
        return self.pages_read / self.pages * 100

    def is_finished(self):
        return self.pages_read == self.pages

    def describe(self):
        if self.is_finished():
            status = "finished"
        else:
            status = f"{self.progress():.0f}% read"
        return f"{self.title} by {self.author}: {status}"


def main():
    shelf = [
        Book("The Hobbit", "J.R.R. Tolkien", 310),
        Book("Matilda", "Roald Dahl", 240),
        Book("Holes", "Louis Sachar", 272),
    ]

    shelf[0].read(120)
    shelf[1].read(150)
    shelf[1].read(100)

    print("My reading list")
    for book in shelf:
        print(f"- {book.describe()}")

    finished = [book for book in shelf if book.is_finished()]
    print(f"Books finished: {len(finished)} of {len(shelf)}")


if __name__ == "__main__":
    main()
```

Output:

```text
My reading list
- The Hobbit by J.R.R. Tolkien: 39% read
- Matilda by Roald Dahl: finished
- Holes by Louis Sachar: 0% read
Books finished: 1 of 3
```

*Matilda* got 250 pages of reading but only has 240, so `read()` stops at the end. Notice that `describe()` calls `self.is_finished()` and `self.progress()`: inside a class, methods reach each other through `self`. The comprehensions from lesson 18 work on objects too.

## Exercise

Write a script called `bank_account.py` with a `BankAccount` class.

- `__init__` takes the owner's name and a starting balance, which defaults to `0`.
- A `deposit(amount)` method adds money to the balance.
- A `withdraw(amount)` method takes money out, but if there isn't enough, it prints a message and leaves the balance unchanged.
- A `describe()` method returns a string like `Maya: 120.00`.
- In `main()`, create two accounts, make some deposits and withdrawals (one too big), then print both.

Hint: default values work in `__init__` just like in lesson 16, as in `def __init__(self, owner, balance=0):`. Check `if amount > self.balance:` before subtracting.

## Recap

- A class is a blueprint, and an object is one thing built from it, like `Book("Holes", 272)`.
- `__init__` runs automatically when you create an object and sets up its attributes.
- `self` is the object itself. Store attributes with `self.name = value`.
- Methods are functions inside a class. They take `self` first and are called with `object.method()`.
- Each object keeps its own attributes, so one class can make many independent objects.

## Code for this lesson

The code for this lesson is in code/24-classes-and-objects/.
