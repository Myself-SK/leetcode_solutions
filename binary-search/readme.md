# Binary Search

**LeetCode Problem:** [#704 - Binary Search](https://leetcode.com/problems/binary-search/)

## Problem

Given a sorted array of distinct integers `nums` and a target value, return the index of the target. Return `-1` if the target is not in the array.

## Approach Method

Use iterative binary search. Compare the target with the middle element and discard the half of the search range that cannot contain the target.

## Solution Approach

1. Set `left` to the first index and `right` to the last index.
2. While `left` is less than or equal to `right`, calculate the middle index.
3. If `nums[mid]` equals the target, return `mid`.
4. If `nums[mid]` is greater than the target, search the left half by setting `right = mid - 1`.
5. Otherwise, search the right half by setting `left = mid + 1`.
6. If the range becomes empty, return `-1` because the target is not present.

## Data Structure Used

- **Sorted array:** Provides the ordering needed to decide which half to discard.
- **Two indices (`left` and `right`):** Track the current search range. No additional data structure is used.

## Time Complexity

- **O(log n):** Each comparison halves the remaining search range.

## Space Complexity

- **O(1):** The iterative solution uses a constant amount of extra space.