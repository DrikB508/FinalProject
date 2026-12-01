# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```text
=== PART 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3
=== PART 2: Same values, different insertion order ===




Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: (True, 3)
Tree B search comparisons for largest value: (True, 12)
=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
=== REFLECTION ===
See comments above for the reflection table.

```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - *A "guess higher / guess lower" game works. Say what a node corresponds to.*
   Picture this; I'm thinking of a number from 1-100 and you're guessing it. If you just guess 1, 2, 3, and so on, then if my number is 100, then you would be spending quite a long time just guessing numbers. However, if I told you whether your guess was lower or higher, than you could guess 50, then 75, than 87, until you get to 100. This behavior of halving the possible numbers each time is sort of how a binary tree works. 

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
Tree A in my code was built from a mixed order, while Tree B was sorted. Tree B ended up just forming a line of nodes, which is pretty much identical to a sorted array.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
A tree uses less expensive disk reads, since you can fit billions of elements in just a few levels of the tree. This reduces seek time, making it a good fit for the job.
