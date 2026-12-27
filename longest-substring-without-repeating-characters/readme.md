# Longest Substring Without Repeating Characters

**LeetCode Problem:** [#3 - Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

## Problem

Given a string `s`, find the length of the longest substring that contains no repeated characters.

## Approach Method

Use the sliding window technique with two pointers and a frequency counter.

## Solution Approach

1. Use `left` to mark the start of the current substring and `right` to mark the end.
2. Maintain a counter that stores the frequency of each character in the current window.
3. Add the character at `right` to the counter.
4. If a character appears more than once, move `left` forward and decrease the frequency of the characters removed from the window.
5. Continue until every character in the window is unique.
6. Update `max_len` with the length of the current window.
7. Return `max_len` after all characters have been processed.

## Data Structure Used

- **Sliding Window:** Tracks the current substring with the `left` and `right` pointers.
- **Hash Map / Counter:** Stores the frequency of each character in the current window.
- This allows the solution to identify duplicate characters while shrinking the window.

## Time Complexity

- **O(n):** Both pointers traverse the string, and each character is added and removed at most once.

## Space Complexity

- **O(k):** The counter stores at most `k` distinct characters, where `k` is limited by the character set.
- This is **O(min(n, k))** in terms of the input size and character set.