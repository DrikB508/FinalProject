"""
Pivot Points -- Building and Benchmarking Quicksort
Chapter 4: Divide and Conquer

This starter file scaffolds three parts:
  Part 1: D&C warm-up recursive functions
  Part 2: Quicksort implementation (standard + stretch pivot strategies)
  Part 3: Empirical benchmarking of quicksort on different input shapes

Fill in every TODO. Do not change the function signatures or the entry-point
guard at the bottom of this file.
"""

import time
import random


# ---------------------------------------------------------------------------
# PART 1: Divide & Conquer warm-ups
# ---------------------------------------------------------------------------

def recursive_sum(arr):
    """
    Recursively sum the elements of arr.

    Base case: TODO -- state the base case here (what does an empty list sum to?)
    Empty List simply sums to 0 and list with length 1 sums to its 1st element
    Recursive case: TODO -- state how the problem shrinks each call
    With each call, we just return the first element + the sum of the rest of the list
    """
    if len(arr) < 2:
        return arr[0] if len(arr) == 1 else 0
    else:
        return arr[0] + recursive_sum(arr[1:])


def recursive_count(arr):
    """
    Recursively count the number of elements in arr.

    Base case: TODO -- state the base case here
    An array with length 0 or 1
    Recursive case: TODO -- state how the problem shrinks each call
    We simply do 1 + the count of the rest of the list
    """
    # TODO: implement the base case check (empty list -> 0)
    # TODO: implement the recursive case (1 + recursive_count of the rest)
    if len(arr) < 2:
        return len(arr)
    else:
        return 1 + recursive_count(arr[1:])


def recursive_max(arr):
    """
    Recursively find the maximum value in arr.

    Error case: an empty list has no maximum -- raise ValueError.
    Base case: TODO -- state the base case here (hint: single-element list)
    The base case is a single element list
    Recursive case: TODO -- state how the problem shrinks each call
    We shrink the problem by taking the max of the rest of the list minus the first element and cmparing it with the first element to find the true maximum
    """
    # TODO: if arr is empty, raise ValueError -- the maximum is undefined
    # TODO: implement the base case check (single element list -> that element)
    # TODO: implement the recursive case (compare first element to max of rest)
    if arr == []:
        raise ValueError("An empty list has no maximum")
    if len(arr) == 1:
        return arr[0]
    else:
        sub_max = recursive_max(arr[1:])
        return sub_max if sub_max > arr[0] else arr[0]


def binary_search_recursive(arr, target):
    """
    Recursively search for target in a SORTED list arr.
    Return the index of target if found, else -1.

    Base case: TODO -- state the base case(s) here (empty search range, or found)
    An empty array or a range where low is higher than high returns -1. If the element is found (arr[mid] == target) we return the mid index
    Recursive case: TODO -- state how the search range shrinks each call
    We shrink the call by recursing on the left and right halves of the array
    """
    # TODO: write an inner helper(low, high) that does the recursion
    # TODO: implement base case(s) -- if low > high the range is empty, return -1
    # TODO: find the middle index with (low + high) // 2
    # TODO: compare arr[mid] to target and recurse on the correct half
    #       (recurse with mid + 1 or mid - 1, never mid, or the range won't shrink)
    def helper(low, high):
        if low > high:
            return -1
        else:
            mid = (low + high) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                return helper(low, mid-1)
            else:
                return helper(mid+1, high)
    return helper(0, len(arr)-1)


# ---------------------------------------------------------------------------
# PART 2: Quicksort
# ---------------------------------------------------------------------------

def quicksort(array, pivot_strategy="first"):
    """
    Sort array using the quicksort divide-and-conquer algorithm.
    Return a NEW list. Do not modify the caller's list.

    pivot_strategy: one of "first", "random", "middle"
        "first"  -- standard tier: pivot index 0
        "random" -- stretch tier: random.randrange(len(array))
        "middle" -- stretch tier: len(array) // 2
    Any other value must raise ValueError.

    Base case: TODO -- state the base case here (array length < 2)
    When the array has none or one element
    Recursive case: TODO -- state how the problem shrinks each call
    We shrink the problem by partitioning the array and recursing on those
    (pick pivot, partition into less/greater_or_equal, recurse, concatenate)
    """
    # TODO: implement the base case (arrays of length < 2 are already sorted)

    # TODO: choose the pivot INDEX based on pivot_strategy
    #   "first"  -> 0
    #   "random" -> random.randrange(len(array))
    #   "middle" -> len(array) // 2
    #   anything else -> raise ValueError

    # TODO: save the pivot value, then build 'rest' -- every element EXCEPT the
    #       one at the pivot index. Remove by index, not by value: removing by
    #       value drops the wrong element when the list contains duplicates.

    # TODO: build 'less' (elements < pivot) and 'greater_or_equal' (>= pivot)
    #       from 'rest'. Using < and >= keeps every duplicate exactly once.

    # TODO: recursively sort both partitions, then concatenate
    #   return quicksort(less, pivot_strategy) + [pivot] + quicksort(greater_or_equal, pivot_strategy)

    if len(array) < 2:
        return array
    else:
        if pivot_strategy == "first":
            pivot_index = 0
        elif pivot_strategy == "random":
            pivot_index = random.randrange(len(array))
        elif pivot_strategy == "middle":
            pivot_index = len(array)//2
        
        pivot = array[pivot_index]
        rest = array[:pivot_index] + array[pivot_index + 1:]
        
        greater = [i for i in rest if i > pivot]
        lesser = [i for i in rest if i <= pivot]

        return quicksort(lesser, pivot_strategy) + [pivot] + quicksort(greater, pivot_strategy)


# ---------------------------------------------------------------------------
# PART 3: Empirical worst-case vs average-case investigation
# ---------------------------------------------------------------------------

def measure_time(arr, pivot_strategy):
    """
    Time how long quicksort takes to sort a COPY of arr using the given
    pivot_strategy.

    Return:
      - the elapsed time in seconds (a nonnegative float), or
      - None if the sort reached Python's recursion limit.

    A poor pivot on already-ordered data produces one-sided partitions and a
    recursion depth of about n, which can exceed Python's limit. That is a real
    experimental result for this lab, not a bug -- report it, do not hide it by
    raising the global recursion limit.
    """
    # TODO: record a start time using time.perf_counter()

    # TODO: call quicksort(list(arr), pivot_strategy) inside a try block so the
    #       original arr is untouched. Catch RecursionError and return None.

    # TODO: record the elapsed time (perf_counter() - start)

    # TODO: verify the result against Python's built-in sorted(arr).
    #       If they differ, raise RuntimeError -- a wrong answer must not be
    #       reported as a successful timing.

    start = time.perf_counter()
    try:
        quicksorted = quicksort(list(arr), pivot_strategy)
    except RecursionError:
        return None
    elapsed = (time.perf_counter() - start)
    if quicksorted != sorted(arr):
        raise RuntimeError("The array was sorted wrong")
    return elapsed


def run_benchmark(unsorted_list, sorted_list, reverse_sorted_list):
    """
    For each input shape (unsorted, sorted, reverse-sorted) and each pivot
    strategy ("first", "random"), measure the quicksort run time and print one
    tabulated row per combination.

    All six rows must print. When measure_time returns None, print
    "RecursionError" for that row and CONTINUE with the remaining cases.

    Students should observe:
      - "first" pivot on sorted/reverse-sorted data is much slower (O(n^2))
        and may not finish at all before hitting the recursion limit
      - "random" pivot removes that worst-case behavior on average
    """
    input_shapes = {
        "unsorted": unsorted_list,
        "sorted": sorted_list,
        "reverse sorted": reverse_sorted_list,
    }
    pivot_strategies = ["first", "random"]

    # TODO: print a header row for the table (shape, strategy, result)

    # TODO: loop over each (shape_name, data) pair in input_shapes.items()
    # TODO:   loop over each strategy in pivot_strategies
    # TODO:     call measure_time(data, strategy)
    # TODO:     if the result is None, the result text is "RecursionError"
    # TODO:     otherwise format the elapsed seconds, e.g. f"{elapsed:.6f} s"
    # TODO:     print the shape name, strategy, and result text
    for (shape_name, data) in input_shapes.items():
        for strategy in pivot_strategies:
            elapsed = measure_time(data, strategy)
            if elapsed == None:
                result = "RecursionError"
            else:
                result = f"{elapsed:.6f} s"
            print(shape_name, strategy, result)


# ---------------------------------------------------------------------------
# Entry point -- this scaffolding is already written for you. Do not change the
# function name, the data it builds, or the guard below.
# ---------------------------------------------------------------------------

def main():
    # Seeded so the random pivot and the shuffled list are reproducible for
    # everyone in the class.
    random.seed(42)

    sample_numbers = [4, 7, 1, 9, 3, 8, 2, 6, 5, 10, 0, -3]

    print("Part 1: Divide & Conquer warm-ups")
    print("recursive_sum:", recursive_sum(sample_numbers))
    print("recursive_count:", recursive_count(sample_numbers))
    print("recursive_max:", recursive_max(sample_numbers))

    sorted_sample = sorted(sample_numbers)

    print(
        "binary_search_recursive (target=8):",
        binary_search_recursive(sorted_sample, 8),
    )
    print(
        "binary_search_recursive (target=99):",
        binary_search_recursive(sorted_sample, 99),
    )

    print("\nPart 2: Quicksort")
    print("first pivot:", quicksort(sample_numbers, "first"))
    print("random pivot:", quicksort(sample_numbers, "random"))
    print("middle pivot:", quicksort(sample_numbers, "middle"))

    print("\nPart 3: Benchmark")

    # All three shapes hold the SAME values in different orders, so any timing
    # difference comes from the ordering and the pivot rule -- nothing else.
    n = 1000

    sorted_list = list(range(n))
    reverse_sorted_list = list(reversed(sorted_list))
    unsorted_list = sorted_list.copy()
    random.shuffle(unsorted_list)

    run_benchmark(
        unsorted_list,
        sorted_list,
        reverse_sorted_list,
    )


if __name__ == "__main__":
    main()