# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your sorted lists and your ranked artist output.*

```text

3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']

```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - *Sorting a hand of cards, or picking players for a team, both work.*
   Imagine you are sorting a deck of cards by number, and they are all random. You go through all of them to look for the lowest one. You set that aside in a seperate pile. Now you go through the main pile again to look for the smallest and put that on top of the other pile. Keep doing this and the first pile will be gone, and the second one will be sorted.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - *Answer from what your code does — how many passes, and how much each pass looks at.*
   Selection sort does not just do twice the work for 2n input. Because selection sort runs two nested iterative loops, the operation cost is actually O(n^2), making it do more than double the work for double the input.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
Many people use arrays because of their ability to access them very quickly. Accessing an element of a linked list requires lots of complicated code, but all you need to do in an array is just add the index to the memory address of the first element and you're done. 