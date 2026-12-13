We're back again! As always, placements are taken by me completing the puzzle, then checking the "stats" screen. Unfortunately, this isn't wholly accurate. The stats screen only updates every few minutes. If I am the 3000th to complete a puzzle, then I can either take the first value I see (which is faster) and this may be 2500th; or I can spend ages refreshing the page, and get 3500th. Neither way is a great way to keep score, so I'll include my times as well.

# Day 1
Today was simple enough. We got to use my favourite class (The Counter!) to find the three most common ids. After that we have a bit more of an issue. But Counters are just fancy dictionaries, so we can convert it to a list of tuples, then sort by the number of items and take the smallest three.

Actually, thinking about it, I could probably just use most_common with None and take the last three.

Okay, so rather than converting a Counter to a list of tuples, we can instead use ```Counter.most_common()[-3:]```. most_common without any parameters gives back a sorted list anyway, so we can just take the last three.  


Python, in 3.14 we got heapq max, could we get Counter.least_common? Thanks!

Placement: 835 | 06:10 (WTF that's really good?)

# Day 2

This day wasn't so bad either. I'm predicting now that day 3 will have regex, and day 6 or 7 will have Dijkstra.

Anyway, today's puzzle was rather simple. I nearly used a cycle with it, before I realised that it was definitely more efficient to calculate the movement, rather than just iterating through roygbv over and over.

Part 2 was a bit more interesting, but I quickly figured out the trick to it. As the puzzle says, going from a letter to itself is the most efficient methods. After that, if you look at the given solutions, you can see that the order always starts from r -> v then always goes backwards through roygbv. v -> b, b -> g, and so on.

Which when you think about it, makes sense: r "loops back" to v. So we just continually move backward through the list, meaning every single changeover between letters is only a single move worse than going to the same letter. This has just given me an idea, I'll put it underneath my current code.

Perhaps that explanation doesn't make sense, I feel as if my code is easier to follow.

Placement: 871-1349 | 15:24 (I have a feeling these placements are really inaccurate, I'm going to start giving a range)

# Day 3

Of course it had to be shapes today.

For Part 1, what we want to do is assume that the point we're at is going to be the top-left corner of the square. Any points directly under us would be the bottom-left of the square. From there we can work out the length of each side, and then we can check if the other two corners of our square exist.

Part 2 is a bit trickier. Since we're now working with rotated squares, we now need to work with vectors. This went well enough, and it's very similar to Part 1 anyway. Find two points, check the two possible configurations of the square, then make sure we haven't seen the square yet before adding it to the list of squares.

My code is very ugly, but it's geometry so that's expected. Day 4 Regex, I'm calling it now!

Placement: 1742 - 2356 | 50:06 (I HATE GEOMETRY)

# Day 4

What did I tell you? There was regex... which was entirely optional for my solution, but whatever. 

I unfortunately went to bed quite late, so I woke up, looked at this and decided that I would not be doing well today.

My first solution just brute forced the instruction by finding all the needed letters, and then just rearranging them in increasingly long instructions until it worked.

Obviously this didn't work for the next part, and I eventually realised that I didn't need to guess. You can infer what a question mark is going to be by checking which letters the question mark would line up with. If they were all the same then the question mark had a valid value.
If the weren't all the same, then the placement of the question mark was invalid, and we would have to add an extra character on.

Placement: 1836 - 2078 | 42:55

# Day 5

My initial thought was that this was going to need caching. It seemed obvious, a certain number of options I could choose, with the same inputs giving the same outputs. It turns out that while I could use it, I didn't need it.

"Premature optimisation is the root of all evil" - ~Sun Tzu~ Donald Knuth

It was quite simple in the end. For part 1, count your depth; for part 2, keep track of values and commands. Then keep it all unique by having a set.

I'm not too happy with my current solution, but I have some work to do, so it's unlikely I'll be improving it.

Placement: 980 - 1190 | 34:42

# Day 6

This one was quite fun, though it definitely looked quite scary at the start.

The fact the first puzzle just wanted me to find the central light made me a bit anxious for part 2, but part 2 wasn't that bad at all.

Part 1: The central coordinate is equidistant from all the corners. The manhattan distance to the centre from a corner is going to be sidelength - 1, so we need to find the coord which is that distance from all of the corners. Yay DIJSKTRA!

Part 2: The premise of this part isn't so different from Part 1 as it may seem, except rather than taking distance from the corners, we take the distance from the three points. This is called Trilateration which essentially means drawing three circles of a certain radius and seeing where they overlap. IT IS NOT TRIANGULATION! Triangulation involves using one distance and two angles, hence triANGULation. Using three lateral (shortest straight line) distances is triLATERAtion. Trilateration is the correct word, even if my own spell check is currently giving it a squiggly underline.

I will happily fight anyone who disagrees. Trilateration gave you GPS, self-driving (partially) cars, wireless VR (if you use base stations), and so much more! Yet you disrespect it by attributing it's noble contributions to it's cousin. Shame on thee.

Placement: 770 - 874 | 57:50 (Let's GOOOOOO!)

# Day 7

Oof, my first "super-hour" (the opposite of sub is super, but super-hour isn't a thing?) day, and it took over seven hours. Perhaps this is some sort of karma.

My first solution was probably quite ordinary. At first I wanted to create a Location class, but I decided that would likely not be necessary as I assumed that each label would only have a single rule (oh how wrong I was). It solved Part 1 for me, and so I hoped it could take me to part 2.

Imagine my surprise when I got an output for part 2! It had a negative number in it, but I was certain it was fine. It wasn't. At this point, I knew vaguely what to do. I would have to turn each offset into a two way connection, and if I managed to get any two points on an in-between I could create an offset. For something like this, I needed a Location class. This of course meant that each label could have multiple offsets, and I then discovered that they could have multiple in-betweens too.

Eventually it was getting close to when I would have to leave, so I decided to check the subreddit. The first thing I see is that I've been doing it all wrong! I needed to use MatPlotLib! And after 8 minutes, I realised that plotting things was a joke, not the actual solution. And so I went searching further and came across Z3.

Why solve the challenge, when you can get Microsoft to do it for you! Some people call this dirty cheating. I however, am once again ignoring the calls to learn Gaussian elimination and am instead learning a cool new python library!

Originally, I took my original solution with all of it's data and fed it into Z3, but something there went wrong because it kept coming up as unsatisfiable. So in the end I just fed the original input in, and that seemed to work just fine.

Placement: 3717 - 3774 | 07:35:02

# Day 8

Not my best showing, but luckily (or perhaps unluckily) the problem was not my idea, but rather how badly I programmed it.

Part 1, I obviously brute forced, but I already knew that the next part was just going to be having a larger input.

During Part 1, I noticed that we were adding n+1 each time, meaning if we ignore the first 5 chars it's just triangle numbers. Since we know where the letter is going to be, we can find it's distance to the next largest triangle number, then find it's original position at (the triangle number's base + the distance). Repeat this enough times and you get a nice small number you can just brute force.

Unfortunately, I kept messing up which numbers I was using and whether I needed to add or subtract ```len(inp[0])```. This was made worse by the face that the example input has the correct ```dceacbed``` at the 11th triangle, but if you accidentally add the 12th, then a second incorrect ```dceacbed``` appears!

Placement: 2570 - 2619 | 02:19:29

# Day 9

It's not going well today, what with vscode deciding my mouse inputs didn't matter anymore, and the fact that today's puzzle feels rather difficult.

I'm currently hoping Part 2 will brute force with some basic backtracking. But usually I have sudden great ideas during the writeups so maybe there's a super-secret algorithm that I'm being an idiot and have forgotten.

When I first saw the grid I first thought Dijkstra, but after looking a bit closer I could maybe do something with a graph, but that probably wasn't going to work out. I personally thought that part 2 was going to be something like 2024s universe expansion, where the lines would all be elongated (it wasn't). So my first solution was simply to go over the entire grid and just do a quick check of each tile's neighbours and then assign values accordingly.

Part 2 was (is) a lot more annoying. My current solution essentially goes along the path until it finds an unmarked spot. It then calculates all the possible values that could go there, chooses the first one, then moves on. If we get stuck, then we backtrack until we come across one of the spots that we marked in. We then go to the next possible value, and if there are none left, backtrack even further.

Unfortunately, it's been longer than I would like, and I'm still on 141 spaces visited. I feel like there's a specific algorithm I'm missing.

Fine. It's not going to work. I swear if it's Dijkstra.


So, it's apparently a Hamiltonian Cycle. Now I get to read a Geeks for Geeks article.

Good News, turns out I've had the right idea. Bad news, there is no super-secret algorithm. I may need to turn this into a graph to get the maximum efficiency out of it, but judging by how I just had to fix a copy-paste error, I'm probably just an idiot.

Nevermind, I'm turning this into a graph.

This unfortunately didn't help as much as I'd hoped it would. I know it's dirty, but I've just checked and there is apparently a z3 equivalent by Google which could do this for me...

As with all of my best solutions, I'm going to rewrite it back to how it was before; graphs aren't working with me. Wow that or-tools CP-SAT solver is looking really tempting right now.

Okay, I've gone back to the subreddit and my goat Emil just posted a great visualisation. And just for funsies, it's slightly similar to my very first solution. At this point, I'm just going to study someone's answer until I understand it.

I am at the point of understanding the solution that I can sort of understand it, I'm going to try and comment it correctly. It's slow and awful, but it get's the right answer eventually. To put it simply, I'm unhappy with it, but this is how I learn.

Did you know that 9 is just 6 upside down? That's right, 2024 is biting me again.

Placement: 3543-3564 | 12:13:03 (Oof)

# Day 10

Yay, Dijkstra! Well, it was later A*, but I liked combining the two. Today was rather fun, but my mood has still been dampened from yesterday, so I probably grumbled a bit too much at it. I haven't implemented A* in quite a while, so I had to go all the way back to EveryBody Codes' Quest 13 from 2024.

After that, it was mostly my own stupidity which kept getting to me. Not resetting newRegion while making the new region, comparing new distances to CNodes rather than newNodes; that sort of stuff.

Part 1 was a simple Dijkstra, nothing too difficult about it. Though it was in Part 2 that I realised that I had been moving the shelters to the robots rather than the other way around.

Part 2 was a bit more complicated. I firstly made it so that every robot started at (0, 1) and shifted each grid over. This was really just for my head, I'm pretty sure it's unnecessary (it is, I've now gotten rid of it). It was looking like A* already by this point. I then started thinking of what to use for my Heuristic. My original plan was to use the distance from the optimal path, but that looked rather finicky; I then realised that I could just use the distance to the end as the heuristic, all I would need to do is swap my start and end points.

After that, I went about thinking how I would properly keep the A* going for multiple robots. I eventually went with just storing them as a list of tuples. It honestly took longer to code this than I would like (nearly 3 hours :\\), but it all worked out in the end. 

Placement: 1499-1521 | 02:40:37

# Day 11

Today's was rather fun, even if it did take longer than yesterday. The first part was rather simple, though it turns out that I could have just used the exec command, but oh well.

Part 1: I converted the instructions to a custom class, then just went through the instructions
Part 2: My first attempt was just to use a recursive solution. This unfortunately didn't work, but really, was I expecting it to? Reversing the instructions was quite easy. The opposite of addition is subtraction, and the inverse of subtracting from a number is to subtract using the answer you got.

After some thinking, and attempts to optimise my recursion, I took a peek at the solution's thread, and I saw that people were saying it was similar to 2023 Day 5. Which confused me. Because I completed that in 2023 during my first ever AoC (which I'm pretty sure is on a private repo somewhere). And that day was all about ranges.

So I converted my solution to use ranges, and after a couple off by one errors, incorrect indentation mishaps, and completely forgetting to reset things that I reuse I finally got the right answer.

Placement: 1528-1556 | 02:59:46


# Day 12

I had some dread with today's challenge, and for some reason today I spent a lot more time coding than thinking. With how large the numbers were getting, it was clear that you would have to slowly abstract upwards to larger and larger collections of squares.

Unfortunately, I began having caching issues, mostly due to the fact that copying dictionaries in Python doesn't always work as you would expect. But eventually I got over that. Again, while the initial idea came to me quite readily, actually implementing it took a lot of effort, but still it was fun. And this year, I finally joined a private leaderboard (my Uni's)... And I'm currently sitting at the top as the only one who's completed days 10-12. Perhaps I should learn how to better program projects rather than silly puzzles.

Ah, but who cares. Christmas is saved! I actually had my Christmas dinner today, and it was rather nice.

Merry Christmas, and I shall be back here next year.

Placement: 1449-1477 | 05:13:53