# prayer-room-scheduler

> WIP

Simulates scheduling prayer rooms so the most people get a spot. Overlapping requests are resolved with Weighted Interval Scheduling, weighted by group size.

Tested on the 15 rooms from [umnpray.org](https://umnpray.org).

### the algorithm

Weighted Interval Scheduling (DP),:

```
TBD
```

### the rooms

`rooms/rooms.json` has all 15 rooms scraped from umnpray.org: name, location, campus, size, capacity, amenities, privacy details, and access guide. Capacity ranges from 1 to 45 people (132 total) across East Bank, West Bank, and St. Paul.

### what's here

- `scheduler.py` – the WIS algorithm
- `rooms/rooms.json` –  room data
- `sim/` – the booking simulation (WIP)
- `tests/` – tests

### run it

```bash
python sim/simulate.py
```

### todo

- [x] write tests in tests/
- [ ] next: build the simulation in sim/simulate.py
- [ ] Gather all the rooms and their location and capacity from umnpray.org
- [ ] more test cases
- [ ] multi-room requests
- [ ] write up results

---
Csci 4041 coding problem
