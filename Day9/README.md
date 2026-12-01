# Valid Parentheses — Stack Data Structure

## Difficulty

Easy–Intermediate

## Learning Objectives

- Use a Python list to keep track of opening brackets.
- Apply the stack's last-in, first-out (LIFO) behavior to nested structures.
- Detect a closing bracket that has no matching opening bracket or closes the wrong type.
- Explain why unmatched opening brackets make the final result invalid.
- Analyze a single-pass algorithm and its auxiliary space use.

## Problem Statement

Given a string containing parentheses, braces, and square brackets, determine whether the brackets are valid. A string is valid when every opening bracket is closed by the same type of bracket and brackets close in the correct nested order. An empty string is valid.

For each input, produce the Boolean value `True` or `False`. Try the examples and hints before opening the original script linked at the end.

## Examples

| Input | Expected Output |
| --- | --- |
| `()` | `True` |
| `()[]{}` | `True` |
| `([{}])` | `True` |
| `(]` | `False` |
| `([)]` | `False` |
| `(((` | `False` |
| `}` | `False` |
| Empty string | `True` |

## Constraints and Rules

- The bracket types are `()`, `{}`, and `[]`.
- Each closing bracket must match the most recent opening bracket that has not yet been closed.
- A closing bracket cannot appear without a corresponding opening bracket.
- Every opening bracket must be closed by the end of the string.
- No maximum input length or other character rules have been specified. The original script ignores characters that are not brackets.

## Edge Cases

- Empty input has no unmatched brackets, so it is valid.
- A closing bracket at the start has no opening bracket to match.
- Extra opening brackets remain unmatched after the input ends.
- Correct bracket counts can still be invalid if bracket types or nesting order do not match.

## Progressive Hints

1. Consider what information you need to remember when an opening bracket appears.
2. When a closing bracket appears, which earlier opening bracket should it correspond to?
3. Think about what it means if there is nothing available to match a closing bracket, or if openings remain after the scan finishes.

## Stack Explanation

A **stack** is a collection where the most recently added item is the first one removed. This is called **LIFO**, or **Last In, First Out**. Nested brackets follow the same order: the last opening bracket encountered must be the first one closed.

In Python, a list can serve as a stack. `append()` adds an opening bracket to the top. `pop()` removes the most recently added bracket once its matching close is found. The expression `stack[-1]` reads the top item without removing it, so it can be compared with the current closing bracket before the stack changes.

Check whether the stack is empty before reading `stack[-1]`: if a closing bracket arrives with no opening bracket waiting, there is nothing to match, and indexing an empty stack would also fail. After all characters are processed, the stack must be empty; any remaining opening bracket was never closed.

## Concepts Practiced

Lists, stacks, LIFO ordering, nested structures, matching pairs, Boolean results, and early detection of invalid input.

## Complexity Expectations

For an input string of length `n`, the time complexity is **O(n)** because each character is processed at most once. The auxiliary space complexity is **O(n)** because in the worst case the stack can hold up to `n` opening brackets.

## How to Attempt the Challenge Independently

Write your own version before opening the original script. Trace each example by hand and keep track of the current stack contents. Test valid nesting, wrong bracket types, premature closing brackets, leftover openings, and the empty string. Then compare your behavior with the rules above and explain your complexity. You can also add an alternative implementation under `Day9/solutions/`; see [CONTRIBUTING.md](../CONTRIBUTING.md).

## Example Solution

The original learning attempt is [validParentheses.py](validParentheses.py).
