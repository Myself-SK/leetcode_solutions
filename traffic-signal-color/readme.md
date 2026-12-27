# Traffic Signal Color

**LeetCode Problem:** [#3894 - Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color/)

## Problem

Given a timer value, return the corresponding traffic signal color:

- `0` -> `"Green"`
- `30` -> `"Orange"`
- Values greater than `30` and less than or equal to `90` -> `"Red"`
- All other values -> `"Invalid"`

## Approach Method

Use direct conditional checks to classify the timer value into one of the signal colors.

## Solution Approach

1. Check whether `timer` is `0`. If it is, return `"Green"`.
2. Check whether `timer` is `30`. If it is, return `"Orange"`.
3. Check whether `timer` is greater than `30` and less than or equal to `90`. If it is, return `"Red"`.
4. Return `"Invalid"` for every other timer value.

## Data Structure Used

No additional data structure is used.

The solution uses constant-time conditional comparisons because the timer is a single value.

## Time Complexity

- **O(1):** The function performs a fixed number of comparisons regardless of the input value.

## Space Complexity

- **O(1):** The function uses only constant extra space.