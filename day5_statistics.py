from statistics import mean, median


def summarize(values):
    if not values:
        raise ValueError("Provide at least one observation")
    return mean(values), median(values)


if __name__ == "__main__":
    scores = [10, 12, 14, 16, 98]
    print("Mean and median:", summarize(scores))
    print("Without the largest score:", summarize(scores[:-1]))
