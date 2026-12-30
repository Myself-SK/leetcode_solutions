# 2053. Kth Distinct String in an Array

[LeetCode Problem](https://leetcode.com/problems/kth-distinct-string-in-an-array/)

## Problem

Given an array of strings `arr` and an integer `k`, return the `k`th string that appears exactly once in the array. Preserve the original array order. Return an empty string if fewer than `k` distinct strings exist.

## Approach Method

Use a hash-based frequency counter to find which strings occur exactly once, then scan the array in original order to locate the `k`th one.

## Solution Approach

1. Count the frequency of every string in `arr` using `Counter`.
2. Traverse `arr` again from left to right.
3. If the current string has a frequency of `1`, decrement `k`.
4. When `k` becomes `0`, return the current string.
5. If the full array is scanned without reaching `k`, return `""`.

## Data Structure Used

- **Hash Map / Counter:** Maps each string to its frequency.
- **Array:** Provides the original order needed to select the `k`th distinct string.
- No extra array or list is created beyond the input and the counter.

## Time Complexity

- **O(n):** Building the counter takes O(n), and the array scan also takes O(n) in the worst case.

## Space Complexity

- **O(n):** The counter stores each distinct string and its frequency.