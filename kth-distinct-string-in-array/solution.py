from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        for i in arr:
            if freq[i] == 1:
                k-=1
            if k==0:
                return i
        return ""

s = Solution()
print(s.kthDistinct(["d","b","c","b","c","a"],2))
print(s.kthDistinct(["aaa","aa","a"],1))
print(s.kthDistinct(["a","b","a"],3))
