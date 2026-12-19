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
