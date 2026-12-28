from itertools import pairwise

class Solution:
    def minOperations(self, nums: list[int]) -> int:
        return sum(max(prev - curr, 0) for prev, curr in pairwise(nums))

s = Solution()
print(s.minOperations([3,3,2,1]))
print(s.minOperations([5,1,2,3]))