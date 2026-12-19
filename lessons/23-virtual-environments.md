---
title: Virtual Environments and pip
summary: Create a virtual environment, install packages with pip and share them with a requirements.txt file.
date: 2026-12-20
---

## Why this matters

The standard library is big, but sooner or later you'll want something it doesn't have, like an easy way to call web APIs. Thousands of free packages are one command away with **pip**. A **virtual environment** gives each project its own private set of packages, so installing something for your weather app can never break your to-do app.

## The concept, step by step

### Creating a virtual environment

Open a terminal in your project folder and run:

```bash
python -m venv .venv
```

`-m venv` runs the standard library's `venv` module, which creates a folder called `.venv`. Any name works, but `.venv` is the usual choice. On macOS and Linux, use `python3` here if `python` isn't found.

Inside `.venv` are the environment's own `python` and `pip`, plus a folder for your packages. You never edit it by hand.

### Activating and deactivating

Next, **activate** the environment. Do this in every new terminal window.

On macOS and Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Your prompt now starts with `(.venv)`, and `python` and `pip` point to the environment instead of your main Python install. When you're done, type `deactivate` (on any system) to go back to normal.

### Installing packages with pip

With the environment active, install a package. `requests` is a popular one for talking to websites, and we'll use it properly in lesson 28:

```bash
pip install requests
```

Output (shortened, and your version numbers will differ):

```text
Collecting requests
...
Successfully installed certifi-2026.11.20 charset_normalizer-3.5.3 idna-3.22 requests-2.34.2 urllib3-2.8.1
```

pip also installed the four packages `requests` depends on. `pip list` shows everything in the current environment:

```bash
pip list
```

Output:

```text
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
pip                26.2.1
requests           2.34.2
urllib3            2.8.1
```

All of this lives inside `.venv`. Delete the folder and the packages are gone.

### Saving and restoring with requirements.txt

To let someone else (or future you) rebuild the same environment, save the exact versions:

```bash
pip freeze > requirements.txt
```

`pip freeze` prints each package as `name==version`, and `>` sends that text into a file instead of the screen:

```text
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
requests==2.34.2
urllib3==2.8.1
```

On another computer, create and activate a fresh environment, then install them all at once:

```bash
pip install -r requirements.txt
```

The `-r` means "read the list from this file".

### Keeping .venv out of git

If you share code with git, never commit `.venv`. It holds thousands of files, only works on the computer that created it, and `requirements.txt` already describes how to rebuild it. Tell git to ignore it with a `.gitignore` file in your project folder containing this line:

```text
.venv/
```

Python 3.13 and newer also hide `.venv` from git automatically, but add the line anyway so the project is safe on 3.12.

## Common mistakes

### Forgetting to activate

You installed `requests`, then the next day you open a new terminal and run your script:

```bash
python weather.py
```

```text
ModuleNotFoundError: No module named 'requests'
```

It's the same error you met in lesson 21. A new terminal starts with no environment active, so `python` is your main install, which doesn't have the package. If `(.venv)` is missing from your prompt, activate first. The same goes for `pip install`, or the package lands in the wrong place.

### PowerShell refusing to activate

On Windows, PowerShell sometimes blocks the activation script:

```text
.venv\Scripts\activate : File C:\Users\maya\weather-app\.venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system.
```

This is a Windows safety setting, not a broken environment. Run this once in PowerShell, then activate again:

```bash
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Committing the .venv folder

Without a `.gitignore`, `git status` happily offers the whole environment:

```text
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.venv/
	check_env.py
```

Run `git add .` now and over a thousand package files join your project. Add `.venv/` to `.gitignore` before your first commit.

## Putting it together

Here's a script that reports which Python is running, whether it's in a virtual environment, and whether `requests` is installed. It uses only the standard library:

```python
import sys
from importlib.util import find_spec
from pathlib import Path


def in_virtual_env():
    # Inside a venv, sys.prefix points at the venv folder,
    # while sys.base_prefix still points at the main Python install.
    return sys.prefix != sys.base_prefix


def is_installed(package):
    # find_spec() returns None when Python can't find the package
    return find_spec(package) is not None


def report(packages):
    print(f"Interpreter: {sys.executable}")

    if in_virtual_env():
        print(f"Virtual environment: yes ({Path(sys.prefix).name})")
    else:
        print("Virtual environment: no")
        print("Tip: create one with 'python -m venv .venv' and activate it.")

    for package in packages:
        if is_installed(package):
            print(f"{package}: installed")
        else:
            print(f"{package}: missing")


if __name__ == "__main__":
    report(["requests"])
```

Output (on Windows, before creating an environment):

```text
Interpreter: C:\Users\maya\AppData\Local\Python\pythoncore-3.14-64\python.exe
Virtual environment: no
Tip: create one with 'python -m venv .venv' and activate it.
requests: missing
```

Now run the whole workflow next to the `requirements.txt` from this lesson's code folder, using `.venv\Scripts\activate` on Windows:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python check_env.py
```

Output (the last command):

```text
Interpreter: C:\Users\maya\weather-app\.venv\Scripts\python.exe
Virtual environment: yes (.venv)
requests: installed
```

Your paths will differ. The `sys` module describes the running Python: `sys.executable` is its full path, so you can see it switched to the one inside `.venv`. `find_spec()` looks for a package without importing it.

## Exercise

Set up a project from scratch, then rebuild it.

- Make a new folder called `quote-app` and create a virtual environment in it.
- Activate it and copy `check_env.py` in. Confirm it says `Virtual environment: yes`.
- Install `requests` and save your packages to `requirements.txt`.
- Create a `.gitignore` that ignores `.venv/`.
- Deactivate, delete the `.venv` folder, then create a new one and restore every package from `requirements.txt`.
- Run `check_env.py` again and check that `requests` shows as installed.

Hint: in the fresh environment, `pip list` shows only `pip` until you run `pip install -r requirements.txt`.

## Recap

- `python -m venv .venv` creates a private environment for one project.
- Activate it with `source .venv/bin/activate` or `.venv\Scripts\activate`, and leave with `deactivate`.
- `pip install name` installs a package, and `pip list` shows what's installed.
- `pip freeze > requirements.txt` saves exact versions, and `pip install -r requirements.txt` restores them.
- Put `.venv/` in `.gitignore` and share `requirements.txt` instead.

## Code for this lesson

The code for this lesson is in code/23-virtual-environments/.
