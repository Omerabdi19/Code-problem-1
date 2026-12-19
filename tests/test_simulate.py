import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sim.simulate import (
    DAY_END,
    DAY_START,
    earliest_finish,
    first_come_first_served,
    load_rooms,
    make_requests,
)
from scheduler import weighted_interval_scheduling


def test_loads_all_rooms():
    rooms = load_rooms()
    assert len(rooms) == 15
    assert sum(r["capacity"] for r in rooms) == 132


def test_requests_fit_the_room_and_day():
    rng = random.Random(1)
    for room in load_rooms():
        for start, end, size in make_requests(room, rng, 50):
            assert DAY_START <= start < end <= DAY_END
            assert 1 <= size <= room["capacity"]


def test_wis_never_worse_than_simple_strategies():
    rng = random.Random(2)
    for room in load_rooms():
        for _ in range(20):
            reqs = make_requests(room, rng, 30)
            best = weighted_interval_scheduling(reqs)[0]
            assert best >= first_come_first_served(reqs)[0]
            assert best >= earliest_finish(reqs)[0]


def test_first_come_keeps_first_request():
    reqs = [(600, 660, 2), (600, 630, 9)]
    assert first_come_first_served(reqs) == (2, [(600, 660, 2)])
