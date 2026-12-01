# Binary Search

## Difficulty

Easy

## Topics

Arrays/lists, binary search, searching algorithms, and time complexity.

## Problem Statement

Given a list of integers sorted in ascending order and a target value, implement binary search to find the target's index. Return the index if the target exists; otherwise, return `-1`.

Try solving the challenge before reading the concept explanation or opening the Python solution linked at the end.

## Input and Output

The input consists of a list of integers in ascending order and an integer target. The expected output is the target's zero-based index when it is present, or `-1` when it is absent.

## Examples

### Example 1

- Input: `numbers = [1, 3, 5, 7, 9, 11]`, `target = 7`
- Expected output: `3`

### Example 2

- Input: `numbers = [2, 4, 6, 8, 10]`, `target = 10`
- Expected output: `4`

### Example 3

- Input: `numbers = [1, 3, 5, 7, 9]`, `target = 4`
- Expected output: `-1`

### Example 4

- Input: `numbers = [5]`, `target = 5`
- Expected output: `0`

## Constraints

- The input list is sorted in ascending order.
- Implement binary search manually using a loop.
- Do not use `in`, `.index()`, or built-in searching functions.
- Return `-1` if the target is not found.

## Edge Cases to Test

- An empty list.
- A list containing one element, with the target present or absent.
- A target smaller than every list element or larger than every list element.
- A target at the beginning, middle, or end of the list.
- A target that is not in the list.

If the list contains duplicate values, the task does not specify which matching index to return; a binary search may return any matching index.

## Binary Search Concept

Binary search uses the fact that the input is sorted. Instead of checking every value, it examines the middle value of the current search range. If that value is not the target, the ordering tells us which half cannot contain the target, so that half can be discarded.

## How the Search Range Shrinks

1. Start with a range covering the entire list.
2. Find the middle index and compare its value with the target.
3. If they match, the search is complete.
4. If the target is smaller, continue only in the left half. If it is larger, continue only in the right half.
5. Repeat with the smaller range. If the range becomes empty, the target is absent and the result is `-1`.

Each unsuccessful comparison removes roughly half of the remaining candidates.

## The `left`, `right`, and `middle` Pointers

- `left` is the lowest index still being considered.
- `right` is the highest index still being considered.
- `middle` is an index between them, commonly calculated as `(left + right) // 2`.

When the middle value is too large, move `right` to `middle - 1`. When it is too small, move `left` to `middle + 1`. The loop continues while `left <= right`, so a one-element range is still checked.

## Complexity Expectations

For a list of `n` elements, binary search takes **O(log n)** time in the worst case because the remaining search range is approximately halved at each step. An iterative implementation uses **O(1)** auxiliary space because it stores only a fixed number of indices and values.

## Python Solution

The learning attempt is [binarySearch.py](binarySearch.py).
