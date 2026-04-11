import numpy as np

def ways(n):
    """Return the number of ways to make groups of 5 from n."""
    return n // 5 + 1


def lowest_score(names, scores):
    """find lowest score. """
    low = np.argmin(scores)
    return names[low]


def sort_names(names, scores):
    """sort names greatest to least """
    sorting = scores.argsort()[::-1]
    return names[sorting]


if __name__ == "__main__":
    names = np.array(["Hannah", "Astrid", "Abdul", "Mauve", "Jung"])
    scores = np.array([99, 71, 85, 62, 91])

    print(ways(20))
    print(lowest_score(names, scores))
    print(sort_names(names, scores))
