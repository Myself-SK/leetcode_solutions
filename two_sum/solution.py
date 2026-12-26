class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for idx,val in enumerate(nums):
            complement = target - val
            if complement in seen:
                return [seen[complement],idx]
            seen[val] = idx
        return []

s = Solution()
print(s.twoSum([2, 7, 11, 15],9))
print(s.twoSum([3,2,4],6))
print(s.twoSum([3,3],6))