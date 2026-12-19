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
