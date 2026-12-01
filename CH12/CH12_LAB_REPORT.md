# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```text
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
dog
cat
dog
standard
premium
likes
4.666666666666667
4.666666666666667
```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - *"You're similar to the people around you" is the whole idea.*
   Picture a highschool cafeteria. Everyone has organized into their own cliques. Then you see a kid you don't know, but even though you've never seen him, you can guess that he's a sports-player/jock because he's sitting with all the other jocks. That's sort of the main idea behind K nearest neighbors.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
Picking a k value that's too low can make the system sensitive to noise, but pikcing one too high can make the program run very slowly.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
The features list could be the genre of the movie, its length, and even how many characters it has.
