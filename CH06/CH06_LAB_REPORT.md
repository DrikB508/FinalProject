# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```text
True
True
2
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']

```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - *Asking your friends, then their friends, is exactly it. Say what the queue corresponds to.*
   BFS is basically like if I wanted to find someone I didn't really know that well at a party. I'd ask all of my friends if they could search for them. Then they'd ask their friends until we find them. The queue is like the order we ask everyone. When I'm asking all my friends, I wouldn't make them ask their friends before I'm done asking them all.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
Two people in a network knowing each other is a cycle. If you don't keep track of who you've searched already, then you have an infinite loop. Because if person A connects to person B and person B connects back to A, when I search A's neighbors, I find B, and then when I search B's neighbors I find A again. This would on until the program quits, which is bad.

3. **Where does this show up in real software?**
   - *"People you may know," shortest routes, network hops — pick one and say how it maps.*
   Social networking platforms might use BFS for friend suggestions. If you've ever wondered how instagram knew that you knew someone, BFS might be the answer.