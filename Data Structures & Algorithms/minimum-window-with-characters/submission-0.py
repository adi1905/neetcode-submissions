class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        minLen = 10000000
        ans = ""
        count = {}
        for char in t:
            count[char] = count.get(char, 0) + 1
        i = 0
        j = 0
        zeroC = 0
        sLen = len(s)
        while j < sLen:
            currChar = s[j]
            if currChar in count:
                count[currChar]-=1
                if count[currChar] == 0:
                    zeroC+=1
            while zeroC == len(count):
                if (j - i + 1) < minLen:
                    ans = s[i: j+1]
                    minLen = j - i + 1
                
                if s[i] in count:
                    if count[s[i]] == 0:
                        zeroC-=1
                    count[s[i]]+=1
                i+=1
            j+=1
        return ans
