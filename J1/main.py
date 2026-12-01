from collections import Counter
import math

n = 3


def main():
    counts = Counter()
    with open("input.txt", "r") as file:
        for line in file:
            value = line.strip()
            if value:
                counts[int(value)] += 1
    top_keys = [key for key, _ in counts.most_common(n)]
    least_common_keys = [key for key, _ in counts.most_common()[::-1][:n]]
    product_top = math.prod(top_keys)
    product_bot = math.prod(least_common_keys)

    print("Top keys:", top_keys)
    print("Top Product:", product_top)
    print("Bot key", least_common_keys)
    print("Least Product:", product_bot)


if __name__ == "__main__":
    main()
