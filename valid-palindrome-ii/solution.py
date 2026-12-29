class Solution:
    def validPalindrome(self,s:str)->bool:
        def checkPalindrome(left,right):
            sub = s[left:right+1]
            return sub == sub[::-1]
        left = 0
        right = len(s)-1
        while left<right:
            if s[left] != s[right]:
                return checkPalindrome(left+1,right) or checkPalindrome(left, right-1)
            left+=1
            right-=1
        return True

s = Solution()
print(s.validPalindrome("abc"))
print(s.validPalindrome("abca"))
print(s.validPalindrome("aba"))