# 680. Valid Palindrome II

[LeetCode Problem](https://leetcode.com/problems/valid-palindrome-ii/)

## Problem

Given a string `s`, determine whether it can become a palindrome after deleting at most one character.

## Approach Method

Use two pointers to compare characters from the beginning and end. At the first mismatch, try skipping either the left or right character and check whether the remaining substring is a palindrome.

## Solution Approach

1. Initialize `left` at the start of the string and `right` at the end.
2. While `left < right`, compare `s[left]` and `s[right]`.
3. If the characters match, move both pointers inward.
4. At the first mismatch, check the substring after skipping the left character and the substring after skipping the right character.
5. Return `True` if either substring is a palindrome; otherwise return `False`.
6. If the pointers meet without a mismatch, return `True`.

## Data Structure Used

- **String:** The input is compared from both ends.
- **Two pointers:** Track the current character pair.
- No additional data structure is used. On a mismatch, the helper creates a substring and its reversed copy to check for a palindrome.

## Time Complexity

- **O(n):** The two-pointer scan takes O(n), and at most two substring palindrome checks each take O(n).

## Space Complexity

- **O(n):** The substring and its reversed copy created for the mismatch check require linear auxiliary space.