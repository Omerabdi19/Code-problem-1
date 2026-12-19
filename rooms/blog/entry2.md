The algorithm

Next I had to work out how to choose which bookings to accept for each room. My first thought was to just take the biggest booking first. But that doesn’t always work, as one big booking could block lots of smaller ones that add up to more.

So instead I sorted all the requests by their end time. This lets me find p(j) (the last booking that finishes at or before request j starts) using a binary search, which is much quicker than checking every booking one by one. Then for each request there are only two choices: take it or skip it. Taking it gives its group size plus the best total for the bookings up to p(j). Skipping it gives the best total without it. I simply pick whichever is bigger.

One thing I had to decide was what happens when one booking ends at exactly the same time as the next one starts. Is that a clash? I decided it isn’t. So bookings that touch don’t overlap (which is why p(j) says “at or before”).

Once the table of totals is filled in, the code goes back through it to work out which bookings were actually picked, not just the total. Overall the whole thing runs in O(n log n) time, with the sorting and the binary searches being the slowest parts.

Testing

To check my algorithm actually works, one of my tests tries every possible combination of bookings and compares the best one with my answer. This is fine for a small number of bookings but gets very slow very quickly. Which is exactly why I needed a faster way in the first place!

I also wrote some tests by hand for the tricky cases. These include no bookings at all, bookings that all overlap, bookings that touch, and requests given out of order.
