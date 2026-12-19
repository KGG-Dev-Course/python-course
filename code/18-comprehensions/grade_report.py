def average(scores):
    return sum(scores) / len(scores)


def build_report(names, all_scores, pass_mark):
    averages = {
        name: average(scores) for name, scores in zip(names, all_scores)
    }
    results = {
        name: "pass" if avg >= pass_mark else "fail"
        for name, avg in averages.items()
    }
    return averages, results


def main():
    raw_names = ["  maya", "LEO", "sam ", "ana"]
    all_scores = [[88, 92, 79], [55, 48, 61], [40, 52, 38], [70, 75, 81]]
    names = [name.strip().title() for name in raw_names]

    pass_mark = int(input("Pass mark: "))
    averages, results = build_report(names, all_scores, pass_mark)

    for name in names:
        print(f"{name}: {averages[name]:.1f} ({results[name]})")

    passed = [name for name in names if results[name] == "pass"]
    print(f"Passed: {passed}")


if __name__ == "__main__":
    main()
