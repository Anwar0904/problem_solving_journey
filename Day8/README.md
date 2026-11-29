# Two Sum — Optimized Using a Dictionary (Hash Map)

## Difficulty

Intermediate

## Learning Objectives

- Use a dictionary to make average constant-time lookups by value.
- Find a complement while scanning a list once.
- Track list indices and ensure the two positions are distinct.
- Compare the time and space costs of hash map lookup with nested-loop search.

## Problem Statement

Given a list of integers and a target integer, find two distinct positions whose values add up to the target. Display the two indices in a list. If no pair exists, display `Pair not found`.

Try to solve the problem before reading the approach explanation or opening the script linked at the end.

## Examples

```text
Input: numbers = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

```text
Input: numbers = [3, 3], target = 6
Output: [0, 1]
```

```text
Input: numbers = [1, 2, 3], target = 10
Output: Pair not found
```

## Constraints

The example solution uses a list of integers and an integer target. No input length or numeric range is specified. The two values must come from distinct list positions; a position cannot be used twice.

## Rules

- Return the indices of one matching pair.
- Scan the list from left to right and stop when a visited number is the current number's complement.
- A number and its index are stored as the list is scanned; a repeated number updates its stored index.
- If no matching pair is found, display `Pair not found`.

## Hints

- Hint 1: For each number, ask what value would complete the target sum.
- Hint 2: Check whether that complement has already appeared earlier in the list.
- Hint 3: Keep a dictionary from each visited number to its index. Check for the complement before storing the current number, so one position is never paired with itself.

## Dictionary Approach

As the list is scanned, the dictionary stores each visited number as a key and its index as the value. For the current number, subtract it from the target to get the required complement. If that complement is already a key, its saved index and the current index form the pair. Otherwise, save the current number and index for later lookups.

## Complexity Expectations

For `n` numbers, the expected average time complexity is **O(n)** because each number is scanned once and dictionary lookup and insertion take O(1) time on average. The space complexity is **O(n)** in the worst case because the dictionary can store each number's index.

## How to Submit Your Solution

Add an alternative under `Day8/solutions/`. Explain how your dictionary is used and state the time and space complexity. See [CONTRIBUTING.md](../CONTRIBUTING.md).

## Concepts Practiced

Lists, indices, dictionaries, hash maps, complement lookup, and time/space trade-offs.

## Complexity Challenge

How many dictionary lookups are needed for `n` numbers? What is the maximum number of entries the dictionary may hold?

## Example Solution

The original script is [twoSumOptimized.py](twoSumOptimized.py).
