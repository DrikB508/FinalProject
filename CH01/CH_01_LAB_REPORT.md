# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your printed step counts and describe what your growth chart shows.*

```text
9
10
9
2
128
7
8
256
8
9
1024
10
11
2048
11
12
10
10
3
100
100
6
1000
1000
9
10000
10000
13
100000
100000
16
1000000
1000000
19
10
11

```
As the number of elements grows, the binary search steps only grow by log(n)

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - *The book uses looking up a name in a phone book. Say what corresponds to what.*
   Let's say I am thinking of a number between 0 and 100 and will tell you if your guess is too high or too low. Binary search would ask me if the number was 50 first. I might say that's too high. Then it would ask if it was 25. I might say that's too low. Than it might ask me if it's 37.5. It keeps splitting the list in two depending on if I saw high or low, and takes the middle part.

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - *Answer from what your code does each guess, not from a formula.*
   If you halve the possible options each step, then doubling would only increase it by a step, since you would just have to expend one more step to halve it.

3. **Where does binary search show up in real software?**
Binary search shows up a lot of times in software. One really interesting use case I saw (and it's actually how I first got introduced to the algorithm) was for image scanning. Old color detectors would have to detect against 16000 colors per pixel, making them super slow. However, you can darken the image by a lot, giving you half as many colors to check against. Then you can use the binary search method to drastically speed things up.
