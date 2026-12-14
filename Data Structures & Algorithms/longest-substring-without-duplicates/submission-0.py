class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        refMap = {}
        left = 0
        right = 0
        n = len(s)
        maxLen = 0
        while right < n:
            refMap[s[right]] = refMap.get(s[right], 0)+1
            while refMap[s[right]] > 1:
                if s[left] in refMap:
                    refMap[s[left]] = refMap[s[left]] - 1
                left+=1
            maxLen = max(maxLen, right - left +1)
            right+=1
        return maxLen