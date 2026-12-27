# Find Minimum in Rotated Sorted Array

**LeetCode Problem:** [#153 - Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

## Problem

Given a rotated sorted array of unique integers, return the minimum value in the array.

## Approach Method

Use binary search to find the smallest index whose value is less than or equal to the last element of the array.

## Solution Approach

1. Initialize `left` to the first index and `right` to the last index.
2. Calculate the middle index.
3. If `nums[mid] <= nums[n - 1]`, the middle index may be the minimum or may have a smaller element on its left.
4. Store `mid` as the possible minimum index and continue searching the left half by setting `right = mid - 1`.
5. Otherwise, the minimum must be in the right half, so set `left = mid + 1`.
6. Return `nums[first_min_idx]` after the search finishes.

## Data Structure Used

No additional data structure is used.

- **Binary Search:** Uses two pointers, `left` and `right`, to divide the search range in half.
- The array's sorted and rotated properties eliminate the need for a linear search.

## Time Complexity

- **O(log n):** Each iteration reduces the search range by half.

## Space Complexity

- **O(1):** Only a constant number of variables are used.