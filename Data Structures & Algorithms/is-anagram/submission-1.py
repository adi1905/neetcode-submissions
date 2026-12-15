class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count1 = {}
        count2 = {}
        for i in range(len(s)):
            char = s[i]
            count1[char] = count1.get(char, 0) + 1
        for j in range(len(t)):
            char = t[j]
            count2[char] = count2.get(char, 0) + 1
        
        if len(count1)!=len(count2):
            return False
        for char in count1:
            if char not in count2:
                return False
            elif count1[char]!=count2[char]:
                return False
        return True