# Booking simulation for the 15 UMN prayer rooms.
# Compares Weighted Interval Scheduling with two simple strategies.

import argparse
import json
import os
import random
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

from scheduler import weighted_interval_scheduling

DAY_START = 8 * 60
DAY_END = 22 * 60
LENGTHS = [15, 30, 45, 60]


def load_rooms():
    with open(os.path.join(ROOT, "rooms", "rooms.json")) as f:
        return json.load(f)


def make_requests(room, rng, count):
    # times are minutes after midnight, weight is group size
    requests = []
    for _ in range(count):
        length = rng.choice(LENGTHS)
        start = rng.randrange(DAY_START, DAY_END - length + 1, 15)
        size = rng.randint(1, room["capacity"])
        requests.append((start, start + length, size))
    return requests


def fits(booking, chosen):
    start, end, _ = booking
    return all(end <= s or start >= e for s, e, _ in chosen)


def first_come_first_served(requests):
    # requests are in the order they were sent
    chosen = []
    for r in requests:
        if fits(r, chosen):
            chosen.append(r)
    return sum(r[2] for r in chosen), chosen


def earliest_finish(requests):
    # classic greedy that ignores group size
    chosen = []
    for r in sorted(requests, key=lambda r: r[1]):
        if fits(r, chosen):
            chosen.append(r)
    return sum(r[2] for r in chosen), chosen


STRATEGIES = {
    "WIS": weighted_interval_scheduling,
    "First come": first_come_first_served,
    "Earliest end": earliest_finish,
}


def run(trials, requests_per_room, seed):
    rng = random.Random(seed)
    rooms = load_rooms()
    totals = {name: 0 for name in STRATEGIES}
    requested = 0
    per_room = {room["name"]: {name: 0 for name in STRATEGIES} for room in rooms}

    for _ in range(trials):
        for room in rooms:
            requests = make_requests(room, rng, requests_per_room)
            requested += sum(r[2] for r in requests)
            for name, strategy in STRATEGIES.items():
                served, _ = strategy(requests)
                totals[name] += served
                per_room[room["name"]][name] += served

    return rooms, totals, requested, per_room


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=100)
    parser.add_argument("--requests", type=int, default=40, help="requests per room per day")
    parser.add_argument("--seed", type=int, default=4041)
    args = parser.parse_args()

    rooms, totals, requested, per_room = run(args.trials, args.requests, args.seed)
    t = args.trials

    print(f"{len(rooms)} rooms, {args.requests} requests per room per day, {t} simulated days\n")
    print(f"{'Room':42} {'Cap':>4} {'WIS':>7} {'First come':>11} {'Earliest end':>13}")
    for room in rooms:
        row = per_room[room["name"]]
        print(f"{room['name'][:42]:42} {room['capacity']:>4} "
              f"{row['WIS'] / t:>7.1f} {row['First come'] / t:>11.1f} {row['Earliest end'] / t:>13.1f}")

    print(f"\nPeople asking for a spot per day: {requested / t:.1f}")
    for name, served in totals.items():
        print(f"{name:13} serves {served / t:7.1f} people per day ({100 * served / requested:.1f}% of requests)")

    wis = totals["WIS"]
    for name in ("First come", "Earliest end"):
        print(f"WIS serves {100 * (wis - totals[name]) / totals[name]:.1f}% more people than {name}")


if __name__ == "__main__":
    main()
