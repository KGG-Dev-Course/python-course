---
title: Reading and Writing Files
summary: Save text to files, read it back line by line, append to it, and handle files that don't exist yet.
date: 2026-12-20
---

## Why this matters

Every program you've written so far forgets everything the moment it ends. A to-do list, a high score or a diary is no use if it's gone next time. Write your data to a file, and it's still there tomorrow.

## The concept, step by step

### Writing a file

`open()` opens a file. A `with` block closes it for you when the block ends, even if something goes wrong:

```python
with open("shopping.txt", "w", encoding="utf-8") as file:
    file.write("milk\n")
    file.write("bread\n")
    file.write("eggs\n")
print("Shopping list saved")
```

Output:

```text
Shopping list saved
```

- `"shopping.txt"` is the file name. The file appears in the folder you ran the script from.
- `"w"` means **write**. It creates the file, or empties it first if it already exists.
- `encoding="utf-8"` saves letters like `é` the same way on every computer. Add it every time.

Unlike `print()`, `write()` doesn't start a new line for you. `\n` is the **newline** character: two symbols that count as one character and mark the end of a line.

### Reading the whole file

Leave out the mode and `open()` reads the file. `read()` gives you everything as one string:

```python
with open("shopping.txt", encoding="utf-8") as file:
    content = file.read()
print(content)
print(f"{len(content)} characters")
```

Output:

```text
milk
bread
eggs

16 characters
```

The `\n` characters count towards the 16. The empty line is the file's last `\n` plus the line break `print()` adds.

### Reading line by line

A file works in a `for` loop like a list, one line at a time. Here `enumerate()` from lesson 14 numbers them:

```python
with open("shopping.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line.strip()}")
```

Output:

```text
1. milk
2. bread
3. eggs
```

Each line still ends with `\n`. `strip()` from lesson 4 removes newlines as well as spaces. Without it, you'd get a blank line after every item.

### Adding to a file

Mode `"a"` means **append**: it adds to the end and keeps what's there. A comprehension from lesson 18 reads the lines back:

```python
with open("shopping.txt", "a", encoding="utf-8") as file:
    file.write("apples\n")

with open("shopping.txt", encoding="utf-8") as file:
    items = [line.strip() for line in file]
print(items)
```

Output:

```text
['milk', 'bread', 'eggs', 'apples']
```

Run it again and you'll see `'apples'` twice. Append never removes anything.

### When the file isn't there

Reading a missing file raises a `FileNotFoundError`, which you can catch as in lesson 19:

```python
try:
    with open("notes.txt", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("No notes yet. Start writing some!")
```

Output:

```text
No notes yet. Start writing some!
```

This is normal the first time a program runs, before it has saved anything.

## Common mistakes

### Forgetting the newline

```python
with open("todo.txt", "w", encoding="utf-8") as file:
    file.write("water plants")
    file.write("call grandma")

with open("todo.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Output:

```text
water plantscall grandma
```

`write()` writes exactly what you give it, so the tasks run together. End each one with `\n`.

### Writing a number

```python
score = 42
with open("score.txt", "w", encoding="utf-8") as file:
    file.write(score)
```

```text
TypeError: write() argument must be str, not int
```

Files hold text, so convert first: `file.write(f"{score}\n")`. Anything you read back is a string too, so use `int()` or `float()` to get a number.

### Using "w" when you meant "a"

```python
with open("diary.txt", "w", encoding="utf-8") as file:
    file.write("Monday: went running\n")

with open("diary.txt", "w", encoding="utf-8") as file:
    file.write("Tuesday: rested\n")

with open("diary.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Output:

```text
Tuesday: rested
```

Monday's entry is gone, because `"w"` wipes the file before writing. Use `"a"` to keep adding.

## Putting it together

This script reads a week of temperatures from `temperatures.txt`, which sits next to it:

```text
Mon 14.5
Tue 16.0
Wed 12.5
Thu n/a
Fri 18.0
Sat 19.5
Sun 17.5
```

Thursday's sensor broke. The script skips that line and writes a report to a new file:

```python
def read_temperatures(filename):
    """Return a list of (day, temperature) pairs read from a file."""
    readings = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            day, value = line.split()
            try:
                readings.append((day, float(value)))
            except ValueError:
                print(f"Skipping {day}: '{value}' is not a number")
    return readings


def write_report(filename, readings):
    """Write a short weather report to a text file."""
    temps = [temp for day, temp in readings]
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Weekly weather report\n")
        for day, temp in readings:
            file.write(f"{day}: {temp:.1f} C\n")
        file.write(f"Average: {sum(temps) / len(temps):.1f} C\n")
        file.write(f"Warmest: {max(temps):.1f} C\n")


def main():
    try:
        readings = read_temperatures("temperatures.txt")
    except FileNotFoundError:
        print("Can't find temperatures.txt. Run this script from its own folder.")
        return

    write_report("weather_report.txt", readings)
    print("Saved weather_report.txt:")
    with open("weather_report.txt", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


if __name__ == "__main__":
    main()
```

Run it from inside the lesson's folder, so Python can find `temperatures.txt`:

```bash
cd code/20-files
python weather_report.py
```

Output:

```text
Skipping Thu: 'n/a' is not a number
Saved weather_report.txt:
Weekly weather report
Mon: 14.5 C
Tue: 16.0 C
Wed: 12.5 C
Fri: 18.0 C
Sat: 19.5 C
Sun: 17.5 C
Average: 16.3 C
Warmest: 19.5 C
```

`split()` breaks each line at the space into a day and a value. The new file `weather_report.txt` appears in `code/20-files/`, and because it's opened with `"w"`, each run replaces it. Run the script from another folder and you get the "Can't find" message. We'll cover file paths in lesson 22.

## Exercise

Write a script called `journal.py` that keeps a simple diary.

- Ask the user for today's entry and append it to `journal.txt`. If they type nothing, save nothing.
- Then print every entry with a number in front: `1. ...`, `2. ...`.
- If `journal.txt` doesn't exist yet, print `No entries yet.` instead of crashing.

Hint: mode `"a"` creates a missing file, but reading doesn't, so the printing part needs `except FileNotFoundError`.

## Recap

- `with open(name, mode, encoding="utf-8") as file:` opens a file and closes it for you.
- `"w"` creates or replaces a file, `"a"` adds to the end, and no mode means read.
- `write()` only accepts strings and doesn't add `\n` for you.
- `read()` gives the whole file as one string. A `for` loop gives one line at a time.
- Catch `FileNotFoundError` when a file might not exist yet.

## Code for this lesson

The code for this lesson is in code/20-files/.
