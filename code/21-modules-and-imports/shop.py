from statistics import mean

import pricing
from pricing import format_price


def print_receipt(basket):
    print("Receipt")
    for item, price in basket.items():
        print(f"  {item}: {format_price(price)}")

    prices = list(basket.values())
    print(f"Average item: {format_price(mean(prices))}")
    print(f"Tax rate: {pricing.TAX_RATE * 100:.0f}%")
    print(f"Total with tax: {format_price(pricing.basket_total(prices))}")


def main():
    basket = {"milk": 1.2, "bread": 1.8, "eggs": 2.5, "apples": 2.9}
    print_receipt(basket)


if __name__ == "__main__":
    main()
