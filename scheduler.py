# Weighted Interval Scheduling for prayer room bookings.
# Each request is (start, end, weight), where weight is the group size.

from bisect import bisect_right


def compute_p(requests):
    # p[j] = number of requests that end at or before request j starts
    ends = [end for _, end, _ in requests]
    return [bisect_right(ends, start) for start, _, _ in requests]


def weighted_interval_scheduling(requests):
    if not requests:
        return 0, []

    reqs = sorted(requests, key=lambda r: r[1])
    n = len(reqs)
    p = compute_p(reqs)

    # opt[j] = max(weight_j + opt[p(j)], opt[j-1])
    opt = [0] * (n + 1)
    for j in range(1, n + 1):
        weight = reqs[j - 1][2]
        opt[j] = max(weight + opt[p[j - 1]], opt[j - 1])

    # backtrack to find which requests were picked
    chosen = []
    j = n
    while j > 0:
        weight = reqs[j - 1][2]
        if weight + opt[p[j - 1]] >= opt[j - 1]:
            chosen.append(reqs[j - 1])
            j = p[j - 1]
        else:
            j -= 1
    chosen.reverse()

    return opt[n], chosen


if __name__ == "__main__":
    example = [
        (9, 11, 5),
        (10, 12, 12),
        (11, 13, 6),
        (13, 14, 3),
    ]
    total, picked = weighted_interval_scheduling(example)
    print("Most people served:", total)
    print("Bookings picked:", picked)
