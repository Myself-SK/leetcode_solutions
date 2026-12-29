class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if not (mask >> i & 1) and (mask & need[i]) == need[i]:
                    new_mask = mask | (1 << i)
                    dp[new_mask] = max(dp[new_mask], dp[mask] + score[i] * pos)

        return dp[-1]
    
s = Solution()
print(s.maxProfit(2,[[0,1]],[2,3]))
print(s.maxProfit(3,[[0,1],[0,2]],[1,6,3]))