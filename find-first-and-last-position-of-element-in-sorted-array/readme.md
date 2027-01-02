# 34. Find First and Last Position of Element in Sorted Array

[LeetCode Problem](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

## Problem

Given a sorted integer array `nums` and a `target`, return the first and last indices of the target. If the target does not appear, return `[-1, -1]`.

## Approach Method

Use binary search twice to find the target's boundaries: the first index whose value is greater than or equal to the target, and the first index whose value is greater than the target.

## Solution Approach

1. If `nums` is empty, return `[-1, -1]`.
2. Run binary search for the first index where `nums[index] >= target`. This is the candidate first position.
3. If no such index exists, or the value at that index is not the target, return `[-1, -1]`.
4. Run binary search for the first index where `nums[index] > target`.
5. The last position is one index before that boundary. If no greater value exists, the target's last position is the final array index.
6. Return the first and last positions.

## Data Structure Used

- **Sorted array:** The ordering enables efficient binary searches.
- **Scalar indices:** `left`, `right`, and `mid` track each search range. No additional data structure is used.

## Time Complexity

- **O(log n):** Two binary searches are performed, each taking O(log n).

## Space Complexity

- **O(1):** The searches use a constant amount of auxiliary space.