from collections import Counter


def main():
    counts = Counter()
    with open("example.txt", "r") as file:
        for line in file:
            value = line.strip()
            if value:
                counts[value] += 1
    for value, count in counts.most_common():
        print(f"{value}: {count}")


if __name__ == "__main__":
    main()
