class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0
        n = len(nums)
        for right in range(n):
            if nums[right] !=0:
                nums[left], nums[right] = nums[right], nums[left]
                left+=1

nums = [4,2,0,0,8,7,0]
s = Solution()
s.moveZeroes(nums)
print(nums)