TAX_RATE = 0.2


def add_tax(price):
    return price * (1 + TAX_RATE)


def format_price(amount):
    return f"{amount:.2f}"


def basket_total(prices):
    return add_tax(sum(prices))


if __name__ == "__main__":
    # Quick checks that only run when you start this file directly
    print("Testing pricing.py")
    print(format_price(add_tax(10)))
    print(format_price(basket_total([1.5, 2.5])))
