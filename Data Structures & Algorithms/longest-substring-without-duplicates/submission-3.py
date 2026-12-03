class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        charSet = set()
        for ch in range(len(s)):
            while s[ch] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[ch])
            res = max(res, ch - l + 1)
        return res
            
        