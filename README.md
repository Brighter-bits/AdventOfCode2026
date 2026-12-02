We're back again! As always, placements are taken by me completing the puzzle, then checking the "stats" screen. Unfortunately, this isn't wholly accurate. The stats screen only updates every few minutes. If I am the 3000th to complete a puzzle, then I can either take the first value I see (which is faster) and this may be 2500th; or I can spend ages refreshing the page, and get 3500th. Neither way is a great way to keep score, so I'll include my times as well.

# Day 1
Today was simple enough. We got to use my favourite class (The Counter!) to find the three most common ids. After that we have a bit more of an issue. But Counters are just fancy dictionaries, so we can convert it to a list of tuples, then sort by the number of items and take the smallest three.

Actually, thinking about it, I could probably just use most_common with None and take the last three.

Okay, so rather than converting a Counter to a list of tuples, we can instead use ```Counter.most_common()[-3:]```. most_common without any parameters gives back a sorted list anyway, so we can just take the last three.  


Python, in 3.14 we got heapq max, could we get Counter.least_common? Thanks!

Placement: 835 | 06:10 (WTF that's really good?)

# Day 2



Placement: 871 | 15:24 (I have a feeling these placements are really inaccurate)