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
