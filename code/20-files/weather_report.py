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
