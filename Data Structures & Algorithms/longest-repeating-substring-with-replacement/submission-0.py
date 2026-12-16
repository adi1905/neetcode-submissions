class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i = 0
        j = 0
        count = {}
        n = len(s)
        maxChars = 0
        ans = 0
        while j < n:
            currChar = s[j]
            count[currChar] = count.get(currChar, 0) + 1
            maxChars = max(maxChars, count[currChar])

            if (j-i+1) - maxChars > k:
                count[s[i]]-=1
                i+=1
            ans = max(ans, j-i+1)
            j+=1

        return ans