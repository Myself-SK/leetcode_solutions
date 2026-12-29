# 283. Move Zeroes

[LeetCode Problem](https://leetcode.com/problems/move-zeroes/)

## Problem

Move all zeroes in the array `nums` to the end while keeping the relative order of nonzero elements unchanged. Modify the array in place.

## Approach Method

Use a two-pointer approach. The `right` pointer scans the array, while `left` tracks the position where the next nonzero value should be placed.

## Solution Approach

1. Initialize `left` to `0`.
2. Scan the array using `right` from left to right.
3. When `nums[right]` is nonzero, swap `nums[right]` with `nums[left]`.
4. Increment `left`; it now marks the next position for a nonzero value.
5. After the scan, all nonzero values are at the beginning in their original order, and all zeroes are at the end.

## Data Structure Used

- **Input array:** Modified in place.
- **Two indices (`left` and `right`):** Track the placement position and scan position. No additional data structure is used.

## Time Complexity

- **O(n):** Each array element is visited once.

## Space Complexity

- **O(1):** The array is rearranged in place using constant extra space.