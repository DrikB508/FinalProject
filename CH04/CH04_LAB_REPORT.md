# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your benchmark table — all six rows, including any `RecursionError`.*

```text
Part 3: Benchmark
unsorted first 0.001325 s
unsorted random 0.001597 s
sorted first RecursionError
sorted random 0.001399 s
reverse sorted first RecursionError
reverse sorted random 0.001401 s

```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - *Splitting a pile of papers by last name works. Say what the pivot corresponds to.*
   Lets say you have some exam papers and you want to sort them by grade. Pick the first one and then look at the rest. Split them up into two groups: less than or equal to the first one, or greater than the first one. Then do the same thing to those two groups. Repeat this, and you have sorted papers.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
The worst case is a pivot of index 0 for an array that's already sorted. Randomness makes it so that even if the array is already sorted the chance of the worst case is 1/n.

3. **Where does sorting show up in software you actually use?**
In google sheets or excel, you can sort tables by numerical or alphabetical order, so that would be an example of a real use case