FREEZING = 0


def average(temperatures):
    if len(temperatures) == 0:
        return 0
    return sum(temperatures) / len(temperatures)


def coldest_and_warmest(temperatures):
    return min(temperatures), max(temperatures)


def first_frost(week):
    for day, temperature in week.items():
        if temperature < FREEZING:
            return day
    return None


def describe(temperature):
    if temperature < FREEZING:
        return "frost"
    if temperature < 10:
        return "cold"
    return "mild"


def main():
    week = {
        "Mon": 6, "Tue": 2, "Wed": -3, "Thu": -1,
        "Fri": 4, "Sat": 9, "Sun": 12,
    }
    temperatures = week.values()

    low, high = coldest_and_warmest(temperatures)
    print(f"Average: {average(temperatures):.1f} C")
    print(f"Low: {low} C, high: {high} C")

    frost_day = first_frost(week)
    if frost_day is None:
        print("No frost this week")
    else:
        print(f"First frost: {frost_day}")

    day = input("Check a day: ").strip().title()
    if day in week:
        print(f"{day}: {week[day]} C, {describe(week[day])}")
    else:
        print(f"No reading for {day}")


if __name__ == "__main__":
    main()
