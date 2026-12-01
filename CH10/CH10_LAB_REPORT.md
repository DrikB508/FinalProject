# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

```text
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
(('laptop', 2000, 3), ('guitar', 1500, 1))
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376

```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - *Packing a suitcase, or filling a schedule, both work.*
   Imagine you have a very busy schedule with lots of overlapping events. You want to try to fit in as many things as possible with no overlaps. A greedy algorithm would sort all your events, placing the ones that end sooner first and end later last. Then, you go through all the events and decide whether to keep it in the schedule. You keep an event if it starts after the last event you kept ends. This is greedy because the algorithm doesn't compare each event against every other, checking every possible combination, it just compares it to the last kept event.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
For problems like the scheduling, a bird's eye view of all the classes isn't really needed because there's no need to backtrack to see if you missed a more optimal combination, but for the napsack, the added constraint of space means that some valid combinations are more optimal than other ones, requiring a more exhaustive algorithm to be optimally solved.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
I already a wrote a greedy algorithm earlier this semester with the Huffan tree constructor algorithm. It is optimal, because it is the best way to assign longer character codes to low frequency characters and vice versa, because the highest frequency nodes always end up closest to the top of the tree.
