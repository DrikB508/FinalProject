# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```text
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
Part 2: DFS vs BFS shortest path counterexample
DFS found target node:
<__main__.TreeNode object at 0x7fe61c0ebe00>
BFS found target node:
<__main__.TreeNode object at 0x7fe61c024510>
Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179

```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - *Searching a building floor by floor, versus following one hallway to its end.*

Picture you are lost in a building with many different hallways. You are in the main corridor, and there are many hallways, which have other hallways inside them and so on. BFS go to the entrance of each hallway and see if that is the hallway you need to be in. If it's not, then it notes down the hallway's child hallways to search for later, and looks at another hallway in the corridor it's on. However, DFS will go down an entire hallway, until it either finds the right one, or it will go down another entire hallway structure.

2. **Why do frequent letters get shorter codes? Use your own code table.**
More frequent letters get shorter codes because the encoding algorithm naturally puts them closer to the top of the tree. This means that it doesn't take that many bits to get to their location in the tree. For instance, the letter e in my message appeared 5 times. It has a very short code of 011, whereas q, which appeared only 1 time has a code of 5 bits.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
There is no ambiguity because the way that characters are encoded with the heap structure makes sure that no encoding is a prefix of another. This means you can check the encoded message bit by bit and traverse the tree until you find a leaf and simply print the leaf's character.
 