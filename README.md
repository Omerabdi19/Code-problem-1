# prayer-room-scheduler

Simulates scheduling prayer rooms so the most people get a spot. Overlapping requests are resolved with Weighted Interval Scheduling, weighted by group size.

Tested on the 15 rooms from [umnpray.org](https://umnpray.org).

### the algorithm

Weighted Interval Scheduling (DP):

Each booking request is `(start, end, weight)`, where the weight is the group size. Two requests conflict if their times overlap. A booking that ends exactly when another starts does not conflict.

1. Sort the requests by end time.
2. For each request `j`, find `p(j)`: how many requests end at or before `j` starts. Since the end times are sorted, this is a binary search (`bisect_right`).
3. Fill in the table:

```
OPT[0] = 0
OPT[j] = max(w_j + OPT[p(j)], OPT[j-1])
```

Either we take request `j` (get its group size, then the best we can do with the requests that finish before it starts) or we skip it (the best we can do with the first `j-1` requests).

4. Backtrack from `OPT[n]` to find which requests were picked.

Running time is O(n log n): sorting is O(n log n), each `p(j)` is an O(log n) binary search, and the table and backtracking are O(n).

A simple greedy does not work here. Picking the earliest ending request maximizes the number of bookings, not the number of people, and first come first served can give the room to a group of 2 when a group of 20 wanted it.

### the rooms

`rooms/rooms.json` has all 15 rooms scraped from umnpray.org: name, location, campus, size, capacity, amenities, privacy details, and access guide. Capacity ranges from 1 to 45 people (132 total) across East Bank, West Bank, and St. Paul.

### the simulation

`sim/simulate.py` makes a random day of booking requests for each room and schedules them three ways:

- **WIS**: the dynamic programming algorithm above
- **First come**: accept each request in the order it was sent if the room is still free
- **Earliest end**: the classic greedy that picks the earliest ending request and ignores group size

Each simulated day runs from 8:00 to 22:00. Requests start on the quarter hour and last 15, 30, 45, or 60 minutes. Group size is random from 1 up to the room's capacity. Rooms are scheduled separately since a booking only uses one room.

### results

100 simulated days, 40 requests per room per day, seed 4041:

| Strategy | People served per day | Share of people who asked |
|---|---|---|
| WIS | 1576.5 | 53.5% |
| Earliest end | 1335.5 | 45.3% |
| First come | 1209.0 | 41.0% |

WIS served 30.4% more people than first come and 18.0% more than earliest end. The biggest gains are in the large rooms. In Al Madinah (capacity 45) WIS served 507 people per day against 378 for first come. In Weaver-Densford (capacity 1) every group has size 1, so WIS and earliest end give the same answer, which is what we expect since all weights are equal.

### what's here

- `scheduler.py` – the WIS algorithm
- `rooms/rooms.json` – room data
- `sim/simulate.py` – the booking simulation
- `tests/` – tests for the algorithm and the simulation
- `rooms/blog/` – project blog

### run it

```bash
python sim/simulate.py
python sim/simulate.py --trials 500 --requests 60 --seed 1
```

Run the tests:

```bash
python -m pytest
```

### blog

- [Entry 1: Getting data](rooms/blog/entry1.md)

### todo

- [x] Gather all the rooms and their location and capacity from umnpray.org
- [x] write the WIS algorithm
- [x] write tests in tests/
- [x] build the simulation in sim/simulate.py
- [x] write up results
- [ ] multi-room requests (future work)

---
Csci 4041 coding problem
