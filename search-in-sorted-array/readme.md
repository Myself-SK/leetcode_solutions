# 33. Search in Rotated Sorted Array

[LeetCode Problem](https://leetcode.com/problems/search-in-rotated-sorted-array/)

## Problem

Given an array of distinct integers sorted in ascending order and then rotated at an unknown pivot, return the index of `target`. Return `-1` if the target is not present.

## Approach Method

Use modified binary search. At each step, determine which half of the current range is sorted, then use its bounds to decide whether the target lies within that half.

## Solution Approach

1. Initialize `left` and `right` to the first and last indices.
2. While `left <= right`, calculate `mid` and return it if `nums[mid]` equals the target.
3. If `nums[left] <= nums[mid]`, the left half is sorted:
   - If `target` is in `[nums[left], nums[mid])`, continue in the left half by setting `right = mid - 1`.
   - Otherwise, continue in the right half by setting `left = mid + 1`.
4. Otherwise, the right half is sorted:
   - If `target` is in `(nums[mid], nums[right]]`, continue in the right half by setting `left = mid + 1`.
   - Otherwise, continue in the left half by setting `right = mid - 1`.
5. If the search range becomes empty, return `-1`.

## Data Structure Used

- **Input array:** Its rotated sorted order allows one half of each search range to remain sorted.
- **Two indices (`left` and `right`):** Track the current search range. No additional data structure is used.

## Time Complexity

- **O(log n):** Each iteration eliminates approximately half of the remaining search range.

## Space Complexity

- **O(1):** The iterative algorithm uses a constant amount of extra space.