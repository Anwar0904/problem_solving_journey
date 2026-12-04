# Day 11: Two Pointers and Subarray Sums

Day 11 focuses on working with lists while preserving order, modifying data in place, and counting continuous subarrays. The challenges progress from list traversal with two pointers to a brute-force nested-loop search.

## Learning Objectives

- Identify when two positions in a list can help track progress.
- Distinguish between returning a new list and modifying an existing list in place.
- Preserve element order while transforming a list.
- Define and count continuous subarrays, including when values can be negative or zero.
- Describe time and auxiliary space complexity for each approach.

## Problem 1: Remove Duplicates from a Sorted List

### Problem Statement

Given a sorted list, return a new list containing each distinct value once. Preserve the original order of the values.

### Example

- Input: `[1, 1, 1, 2, 3, 3, 4]`
- Output: `[1, 2, 3, 4]`

### Constraints and Rules

- The input list is sorted.
- Return a new list; do not modify the input list.
- Do not use `set()` or `dict.fromkeys()`.
- Preserve the order of the unique values.

### Concept

Two pointers.

### Complexity

- Time: **O(n)**
- Auxiliary space: **O(n)**

### Python Solution

[Open the original learning attempt](Problem1/removeDuplicates.py).

## Problem 2: Move Zeros to the End

### Problem Statement

Move every zero in a list to the end of that same list. Keep the non-zero values in their original relative order.

### Example

- Input: `[4, 0, 5, 0, 2]`
- Output: `[4, 5, 2, 0, 0]`

### Constraints and Rules

- Modify the original list in place.
- Preserve the relative order of non-zero values.
- Do not use `sort()` or `sorted()`.

### Concept

Two pointers.

### Complexity

- Time: **O(n)**
- Auxiliary space: **O(1)**

### Python Solution

[Open the original learning attempt](Problem2/moveZeros.py).

## Problem 3: Subarray Sum Equals K

### Problem Statement

Given a list of integers and a target `k`, count all continuous subarrays whose values sum to `k`. Count every matching subarray.

### Examples

| Input | Target | Output |
| --- | ---: | ---: |
| `[1, 1, 1]` | `2` | `2` |
| `[1, -1, 0]` | `0` | `3` |
| `[5, -3, 0]` | `2` | `2` |

### Constraints and Rules

- Values may be positive, negative, or zero.
- A subarray must consist of consecutive elements.
- Count all matching subarrays, not just the first one.
- Do not use external libraries or `itertools`.
- Use the brute-force approach for this exercise; no dictionary-based optimization is included.

### Concepts

Nested loops, continuous subarrays, running sum, and brute force.

### Complexity

- Time: **O(n²)**
- Auxiliary space: **O(1)**

### Python Solution

[Open the original learning attempt](Problem3/subarraySumEqualsK.py).

## Concepts Learned

Day 11 practices two-pointer list processing, in-place updates, order preservation, continuous subarrays, running sums, nested iteration, and complexity analysis.
