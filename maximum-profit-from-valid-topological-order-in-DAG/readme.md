# 3530. Maximum Profit from Valid Topological Order in DAG

[LeetCode Problem](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/)

## Problem

Given a directed acyclic graph with `n` nodes, an edge `u -> v` means `u` must appear before `v`. Each node `i` has a score `score[i]`. Assign nodes positions starting from `1` in a valid topological order to maximize the sum of `score[i] * position[i]`.

## Approach Method

Use bitmask dynamic programming to consider all subsets of processed nodes. For each subset, append any unprocessed node whose prerequisites are all already included, and keep the maximum profit for the resulting subset.

## Solution Approach

1. Build a predecessor bitmask `need[i]` for every node `i`. A set bit `u` in `need[i]` means node `u` must be processed before `i`.
2. Create `dp[mask]`, the maximum profit achievable after processing exactly the nodes represented by `mask`. Initialize `dp[0] = 0`; mark other states as unreachable.
3. For each reachable `mask`, the next 1-based position is `mask.bit_count() + 1`.
4. For each node `i` not in `mask`, check whether all its predecessors are included: `(mask & need[i]) == need[i]`.
5. If eligible, transition to `new_mask = mask | (1 << i)` and update its profit with `dp[mask] + score[i] * position`.
6. Return the value for the full mask, which represents processing every node.

## Data Structure Used

- **Bitmasks:** Represent processed-node subsets and each node's prerequisite set compactly.
- **Dynamic programming array:** Stores the best profit for each subset of processed nodes.
- No adjacency list is needed for the transitions because predecessor relationships are encoded in `need`.

## Time Complexity

- **O(E + n * 2^n):** Building predecessor masks takes O(E); for up to `2^n` subsets, the algorithm checks up to `n` nodes.

## Space Complexity

- **O(2^n + n):** The DP array has `2^n` entries, and the predecessor masks use `n` entries.

## Constraints

- `1 <= n <= 22`
- `1 <= score[i] <= 10^5`
- The graph is guaranteed to be a DAG with no duplicate edges.