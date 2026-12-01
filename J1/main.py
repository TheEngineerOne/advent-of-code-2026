from collections import Counter
import math

n = 3


def main():
    counts = Counter()
    with open("example.txt", "r") as file:
        for line in file:
            value = line.strip()
            if value:
                counts[int(value)] += 1
    top_keys = [key for key, _ in counts.most_common(n)]
    product = math.prod(top_keys)

    print("Top keys:", top_keys)
    print("Product:", product)


if __name__ == "__main__":
    main()
