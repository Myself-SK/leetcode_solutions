# 3914. Minimum Operations to Make Array Non Decreasing

[LeetCode Problem](https://leetcode.com/problems/minimum-operations-to-make-array-non-decreasing/)

## Problem

Given an integer array `nums`, one operation selects a subarray and adds a positive integer `x` to every element in that subarray. Return the minimum possible sum of all chosen `x` values needed to make `nums` non-decreasing.

## Approach Method

Use a greedy adjacent-difference method. For every adjacent pair that decreases, add the size of that drop to the answer.

## Solution Approach

1. Iterate over each adjacent pair `(prev, curr)` in `nums` using `pairwise`.
2. If `prev > curr`, the drop `prev - curr` must be compensated by adding at least that much to the later value relative to the earlier one.
3. Add each positive drop to the total. Ignore pairs where `curr >= prev`.
4. Return the total; the required increments can be applied to subarrays so that these drops are repaired with no extra cost.

## Data Structure Used

- **Array:** The input is processed in its original order.
- **Pairwise iterator:** Produces adjacent values without creating a separate list.
- No additional data structure is used; the running total is a scalar.

## Time Complexity

- **O(n):** Each adjacent pair is processed once.

## Space Complexity

- **O(1):** The algorithm uses constant auxiliary space.