"""
Lab: "Write It Down Once" -- Dynamic Programming

Part 1: Measure the waste (naive recursive knapsack + call counter)
Part 2: Fill the grid instead (bottom-up DP knapsack)
Part 3: Point the same technique somewhere else (longest common
        substring vs longest common subsequence)

All data below is hardcoded -- no randomness, no file I/O.
The naive recursion is capped at 18 items so it finishes well inside
the autograder's time budget (2**18 is roughly half a million calls).
"""


# ---------------------------------------------------------------------------
# Part 1: Measure the waste
# ---------------------------------------------------------------------------

def naive_knapsack(items, capacity, index, counter):
    """
    Naive recursive 0/1 knapsack: at each item, either take it or don't,
    and return the best value achievable from items[index:] given the
    remaining capacity.

    items: list of (weight, value) tuples
    capacity: remaining capacity (int)
    index: index of the current item being considered
    counter: a one-element list, e.g. [0], used to count every call
             made to this function (increment counter[0] each call)

    Returns: best value achievable (int)
    """
    # TODO: increment counter[0] to record that this call happened
    counter[0] += 1

    # TODO: implement the base case -- no items left to consider, or
    #       capacity has run out
    if capacity <= 0 or index >= len(items):
        return 0

    # TODO: implement the recursive case -- compute the best value if we
    #       skip items[index], and (if it fits) the best value if we take
    #       items[index]; return the larger of the two
    best_skipped_value = naive_knapsack(items, capacity, index + 1, counter)
    if items[index][0] <= capacity:
        best_unskipped_value = items[index][1] + naive_knapsack(items, capacity - items[index][0], index + 1, counter) 
        return max(best_skipped_value, best_unskipped_value)
    else:
        return best_skipped_value


# ---------------------------------------------------------------------------
# Part 2: Fill the grid instead
# ---------------------------------------------------------------------------

def dp_knapsack(items, capacity):
    """
    Bottom-up dynamic programming knapsack.

    Build a grid with one row per item (plus a row 0 for "no items yet")
    and one column per capacity value from 0 to capacity.

    # TODO: in a comment right here, write ONE complete sentence describing
    #       what grid[i][j] means. For example (write your own words):
    #       "grid[i][j] is the best value for the jth capacity that item i can provide"
    # grid[i][j] stores the best knapsack value using a subset of items up to item i with capacity j.

    Returns: (grid, best_value) where grid is a list of lists and
             best_value is the value in the bottom-right cell.
    """
    rows = len(items) + 1
    cols = capacity + 1

    # TODO: build the grid as a list of lists, rows x cols, initialized to 0
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # TODO: fill the grid row by row using the knapsack recurrence:
    #       grid[i][j] = best value using items up to row i with
    #       capacity j (either skip item i-1, or take it if it fits)
    for i in range(1, rows):
        weight, value = items[i - 1]
        for j in range(cols):
            if weight > j:
                grid[i][j] = grid[i - 1][j]
            else:
                grid[i][j] = max(grid[i - 1][j], value + grid[i - 1][j - weight])


    best_value = grid[rows-1][cols-1]  # TODO: replace with grid[rows-1][cols-1]
    return grid, best_value

def print_grid(grid):
    for idx, row in enumerate(grid):
        print(f"row {idx}: {row}")


# ---------------------------------------------------------------------------
# Part 3: Point the same technique somewhere else
# ---------------------------------------------------------------------------

def longest_common_substring(a, b):
    """
    Return the longest common SUBSTRING of a and b (letters must be
    consecutive in both strings).

    Build a grid where grid[i][j] is 0 on a mismatch between a[i-1] and
    b[j-1], and grid[i-1][j-1] + 1 on a match. Track the largest value
    seen anywhere in the grid and the substring that produced it.
    """
    # TODO: build the grid (len(a)+1 rows, len(b)+1 columns) initialized to 0
    rows = len(a)+1
    columns = len(b) + 1
    grid = [[0 for _ in range(columns)] for _ in range(rows)]

    # TODO: fill the grid using the substring recurrence described above,
    #       keeping track of the maximum value found and its ending position
    max_i = 0
    max_val = 0
    for i in range(1, rows):
        firstLetter = a[i-1]
        for j in range(1, columns):
            secondLetter = b[j-1]
            if firstLetter == secondLetter:
                grid[i][j] = grid[i-1][j-1] + 1
                if grid[i][j] > max_val:
                    max_val = grid[i][j]
                    max_i = i


    # TODO: use the tracked max length/position to slice out the actual
    #       longest common substring from a (or b)
    start = max_i - max_val
    substring = a[start:max_i]

    return substring  # placeholder


def longest_common_subsequence(a, b):
    """
    Return the longest common SUBSEQUENCE of a and b (letters do NOT need
    to be consecutive, just in the same relative order).

    Same grid shape as longest_common_substring, but a different rule:
    on a match, grid[i][j] = grid[i-1][j-1] + 1; on a mismatch,
    grid[i][j] = max(grid[i-1][j], grid[i][j-1]).
    """
    # TODO: build the grid (len(a)+1 rows, len(b)+1 columns) initialized to 0
    rows = len(a)+1
    columns = len(b) + 1
    grid = [[0 for _ in range(columns)] for _ in range(rows)]

    # TODO: fill the grid using the subsequence recurrence described above
    max_i = 0
    max_val = 0
    for i in range(1, rows):
        firstLetter = a[i-1]
        for j in range(1, columns):
            secondLetter = b[j-1]
            if firstLetter == secondLetter:
                grid[i][j] = grid[i-1][j-1] + 1
                if grid[i][j] > max_val:
                    max_val = grid[i][j]
                    max_i = i
            else:
                grid[i][j] = max(grid[i-1][j], grid[i][j-1])
                if grid[i][j] > max_val:
                    max_val = grid[i][j]
                    max_i = i
    # TODO: walk back through the grid (or otherwise reconstruct) to build
    #       the actual longest common subsequence string
    i, j = len(a), len(b)
    result = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif grid[i - 1][j] >= grid[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(result))


# ---------------------------------------------------------------------------
# Entry point -- hardcoded, deterministic scaffolding
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # 20 hardcoded (weight, value) items. Naive recursion is capped at the
    # first 18 of these to stay inside the autograder's time budget.
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50

    print("Part 1: Measure the waste")

    # Run the naive recursion on growing subsets of items: 3, 10, 18.
    # (Not 20 -- 18 keeps 2**n calls around half a million, well inside
    # the 15-second test budget; 20+ would risk blowing it.)
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])

    # TODO: in your own words, describe the growth pattern you observed
    # (it should roughly double each time an item is added) -- print your
    # observation as a plain string, e.g. print("call count roughly doubles")
    print("The call roughly doubles each time an item is added. This is because naive knapsack has a time complexity of 2^n")

    print("Part 2: Fill the grid instead")

    # Use the same 18-item slice for a fair naive-vs-DP comparison.
    comparison_items = items[:18]
    comparison_counter = [0]
    naive_knapsack(comparison_items, capacity, 0, comparison_counter)

    grid, best_value = dp_knapsack(comparison_items, capacity)
    print_grid(grid)
    print(best_value)

    num_cells = (len(comparison_items) + 1) * (capacity + 1)
    print(comparison_counter[0])
    print(num_cells)

    print("Part 3: Point the same technique somewhere else")

    # The book's example pair, plus one more to show the substring vs
    # subsequence disagreement.
    word_a = "hish"
    word_b = "fish"
    word_c = "vista"

    substring_ab = longest_common_substring(word_a, word_b)
    subsequence_ab = longest_common_subsequence(word_a, word_b)
    print(substring_ab)
    print(subsequence_ab)

    substring_ac = longest_common_substring(word_a, word_c)
    subsequence_ac = longest_common_subsequence(word_a, word_c)
    print(substring_ac)
    print(subsequence_ac)

    # TODO: run longest_common_substring and longest_common_subsequence on
    # the SAME pair of strings above and, as a plain print() string,
    # explain why their results can disagree (substring requires the
    # matching letters to be consecutive; subsequence does not).
    print("The two values can disagree because subsequences and substrings are two different things. A substring is a portion of a string that matches with another. The order matters for this. A subsequence is a portion of consecutive letters that match another but the order doesn't matter. That means they can disagree.")

    # -----------------------------------------------------------------
    # Reflection (answer in comments, no code required):
    #
    # 1. What has to be true about a problem for the grid/DP approach to
    #    work at all? (Hint: subproblems that don't depend on each other,
    #    so each cell can be computed once and reused.)
    # In order for dynanmic programming to work, the optimal solution needs to be able to be constructed from the optimal solution of all the sub problems. If that isn't true, then the grid method fails.
    #
    # 2. Name a real tool you've used that is built on this same idea
    #    (e.g. spell-check suggestions, `git diff`, DNA sequence
    #    alignment). Why does it need a DP-style grid?
    # -----------------------------------------------------------------
    # Spellcheck and auto correct are all tools that work with this idea somehow, since they probably use this under the hood for substring matching.
