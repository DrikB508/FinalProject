# Lab Report — Chapter 9: Dijkstra's Algorithm

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the costs table, the parents table, the path, and the
negative-weight result.*

```text
=== Part 1: Book's Start/A/B/Finish graph ===
{'start': inf, 'a': 5, 'b': 2, 'finish': 6}
{'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
['start', 'b', 'a', 'finish']
=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops):
['twin_peaks', 'a', 'b', 'golden_gate']
Dijkstra path (lowest cost):
['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost:
12
=== Part 3: Negative-weight edge breaks Dijkstra ===
{'start': inf, 'a': 2, 'b': -8, 'finish': 6}
{'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
['start', 'a', 'b', 'finish']

```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**
   - *Planning a drive with traffic, or the book's piano trade, both work.*
Let's say that you have a group of satellites that are linked together. You want to send data from Sat A to Sat B in the fastest route. The different links are different qualities. Some are really fast, while others are slow. Dijkstra's would start at SAT A and choose the neighbor with the least delay. Then it update it with that new cost. Then it would find the next unproccessed satellite and do the same until it reaches the end.

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**
You don't want to pick a processed node to avoid doing any more work than you have to. Once a node is processed, it's assumed that no shorter paths to that node exist.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**
Currently, I'm working on a routing software for Low Earth Orbit satellites. You would get the edge weights from many different factors, like link delay, TCP goodput, and various other things. The best route varies depending on what you pick because a route that optimizes for latency, for example, might not be the best for TCP.

