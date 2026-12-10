class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        maxLength = 0
        l = 0
        for i in range(len(s)):
            while s[i] in charSet:
                charSet.remove(s[l])
                l+=1
            charSet.add(s[i])
            maxLength = max(maxLength, len(charSet))
        return maxLength