from collections import Counter
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_count = Counter()
        left = 0
        max_len = 0
        for right, char in enumerate(s):
            char_count[char] +=1
            while char_count[char]>1:
                char_count[s[left]]-=1
                left+=1
            max_len = max(max_len,right-left+1)
        return max_len

s = Solution()
print(s.lengthOfLongestSubstring("abcabcbb"))
print(s.lengthOfLongestSubstring("bbbbb"))
print(s.lengthOfLongestSubstring("pwwkew"))