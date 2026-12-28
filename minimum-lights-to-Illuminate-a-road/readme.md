# 3964. Minimum Lights to Illuminate a Road

[LeetCode Problem](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/)

## Problem

There are `n` positions on a road, indexed from `0` to `n - 1`. For each index `i`:

- If `lights[i] = v` and `v > 0`, a working bulb at `i` illuminates positions from `max(0, i - v)` through `min(n - 1, i + v)`, inclusive.
- If `lights[i] = 0`, there is no working bulb at `i`.

You may install additional bulbs at any positions. Each additional bulb illuminates its own position and up to one position on either side, within the road boundaries. Return the minimum number of additional bulbs needed to make every position visible.

### Examples

| `lights` | Output | Explanation |
| --- | ---: | --- |
| `[0, 0, 0, 0]` | `2` | Two additional bulbs cover the four unlit positions. |
| `[0, 0, 0, 2, 0]` | `1` | The working bulb at index `3` covers indices `1` through `4`; one additional bulb covers index `0` and completes the coverage. |

### Constraints

- `1 <= n == lights.length <= 10^5`
- `0 <= lights[i] <= n`

## Approach Method

Use a difference array to mark the coverage of all working bulbs, then scan the road and greedily count the additional bulbs needed for each consecutive uncovered segment.

## Solution Approach

1. Create a difference array `d` of length `n`, initialized to zero.
2. For every working bulb at index `i` with range `v`, calculate its clipped coverage interval: `l = max(0, i - v)` and `r = min(n - 1, i + v)`.
3. Record the interval in the difference array by adding `1` at `l` and subtracting `1` just after `r` if `r + 1` is still within the road.
4. Scan `d` while maintaining a running sum. A positive sum means the current position is already illuminated; a zero sum means it is not.
5. Count each consecutive run of unilluminated positions. A single additional bulb covers up to three consecutive positions, so a run of length `g` needs `(g + 2) // 3` bulbs.
6. Add the required bulbs whenever a gap ends and after the scan for a trailing gap. Return the total.

## Data Structure Used

- **Difference array:** Stores the start and end changes for each working bulb's coverage interval. A prefix sum recovers the number of bulbs illuminating each position.
- **Scalar counters:** The running coverage, current uncovered-run length, and answer are tracked with integers.
- No additional interval or lookup structure is needed.

## Time Complexity

- **O(n):** One pass marks the working bulbs' intervals and one pass scans the road.

## Space Complexity

- **O(n):** The difference array stores one entry per road position.