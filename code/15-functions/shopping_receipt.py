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
