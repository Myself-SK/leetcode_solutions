class Solution:
    def findMin(self, nums:list[int])-> int:
        n = len(nums)
        left = 0
        right = n-1
        first_min_idx = -1
        while left<=right:
            mid = (left+right)//2
            if nums[mid] <= nums[n-1]:
                first_min_idx = mid
                right = mid-1
            else:
                left = mid+1
        return nums[first_min_idx]

s = Solution()
print(s.findMin([3,4,5,1,2]))
print(s.findMin([4,5,6,7,0,1,2]))
print(s.findMin([11,13,15,17]))