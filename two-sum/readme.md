 
# Two Sum

**LeetCode Problem:** [#1 - Two Sum](https://leetcode.com/problems/two-sum/)

## Problem

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers whose sum equals `target`.

Each input has exactly one valid solution, and the same element cannot be used twice.

## Approach Method

Use a hash map to keep track of values that have already been visited and their indices.

## Solution Approach

1. Iterate through `nums` from left to right.
2. For each value, calculate the complement:
   `complement = target - value`
3. Check whether the complement exists in the hash map.
4. If it exists, return the stored index of the complement and the current index.
5. Otherwise, store the current value and its index in the hash map.
6. Return an empty list if no pair is found.

## Data Structure Used

- **Hash Map / Dictionary:** Maps each visited number to its index.
- This allows constant-time average lookup for the required complement.

## Time Complexity

- **O(n):** Each element is visited once and each hash-map lookup is O(1) on average.

## Space Complexity

- **O(n):** In the worst case, the hash map stores every element from `nums`.