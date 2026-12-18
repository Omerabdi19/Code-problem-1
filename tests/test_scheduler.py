import os
import random
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scheduler import weighted_interval_scheduling, compute_p


def no_overlaps(chosen):
    chosen = sorted(chosen, key=lambda r: r[1])
    return all(chosen[i][1] <= chosen[i + 1][0] for i in range(len(chosen) - 1))


def brute_force(requests):
    best = 0
    for k in range(len(requests) + 1):
        for subset in combinations(requests, k):
            if no_overlaps(subset):
                best = max(best, sum(r[2] for r in subset))
    return best


def test_empty():
    assert weighted_interval_scheduling([]) == (0, [])


def test_single_request():
    assert weighted_interval_scheduling([(9, 10, 4)]) == (4, [(9, 10, 4)])


def test_no_overlaps_picks_all():
    reqs = [(9, 10, 3), (10, 11, 5), (12, 13, 2)]
    total, chosen = weighted_interval_scheduling(reqs)
    assert total == 10
    assert chosen == reqs


def test_all_overlap_picks_heaviest():
    reqs = [(9, 12, 4), (10, 13, 20), (11, 14, 7)]
    assert weighted_interval_scheduling(reqs) == (20, [(10, 13, 20)])


def test_two_small_beat_one_big():
    reqs = [(9, 13, 10), (9, 11, 6), (11, 13, 6)]
    total, chosen = weighted_interval_scheduling(reqs)
    assert total == 12
    assert chosen == [(9, 11, 6), (11, 13, 6)]


def test_one_big_beats_two_small():
    reqs = [(9, 13, 15), (9, 11, 6), (11, 13, 6)]
    assert weighted_interval_scheduling(reqs) == (15, [(9, 13, 15)])


def test_touching_requests_do_not_overlap():
    reqs = [(9, 10, 5), (10, 11, 5)]
    assert weighted_interval_scheduling(reqs)[0] == 10


def test_unsorted_input():
    reqs = [(13, 14, 3), (9, 11, 5), (11, 13, 6), (10, 12, 12)]
    total, chosen = weighted_interval_scheduling(reqs)
    assert total == 15
    assert chosen == [(10, 12, 12), (13, 14, 3)]


def test_same_time_requests():
    reqs = [(9, 10, 3), (9, 10, 8), (9, 10, 5)]
    assert weighted_interval_scheduling(reqs) == (8, [(9, 10, 8)])


def test_compute_p():
    reqs = [(9, 11, 1), (10, 12, 1), (11, 13, 1), (13, 14, 1)]
    assert compute_p(reqs) == [0, 0, 1, 3]


def test_does_not_change_input():
    reqs = [(13, 14, 3), (9, 11, 5)]
    copy = list(reqs)
    weighted_interval_scheduling(reqs)
    assert reqs == copy


def test_matches_brute_force():
    rng = random.Random(4041)
    for _ in range(300):
        reqs = []
        for _ in range(rng.randint(0, 8)):
            start = rng.randint(0, 20)
            reqs.append((start, start + rng.randint(1, 6), rng.randint(1, 45)))
        total, chosen = weighted_interval_scheduling(reqs)
        assert total == brute_force(reqs)
        assert total == sum(r[2] for r in chosen)
        assert no_overlaps(chosen)
