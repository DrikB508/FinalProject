# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```text
555-1234
Not found
Allowed to vote
Already voted!
Allowed to vote
MISS:
Contents of http://site.test/home
MISS:
Contents of http://site.test/about
HIT:
Contents of http://site.test/home
MISS:
Contents of http://site.test/contact
HIT:
Contents of http://site.test/home
10
20
None
0.6
6
3
8
4

```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - *Mailboxes in a lobby, or a coat check, both work. Say what the hash function corresponds to.*
   A hash table is like a filing cabinet. You simply look at the correct numbered drawer to get the file you need. The hash function is the thing that tells you the drawer number based on the kind of file you need to put in.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
If you have a particularly bad hash function and all elements are put in the same key of the hash table, then looking up anything in that key takes O(n) time

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
Whenever we use webpages, they often cache data in order to avoid wasting time getting fresh data. In video games, data about the things the player does or the world around the player is cached for speed, something that is especially important for games, since they need to run in real time.
