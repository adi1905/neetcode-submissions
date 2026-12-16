class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count = {}
        for char in s1:
            count[char] = count.get(char, 0)+1
        
        zeroCounter = 0
        i = 0
        j = 0
        while j < len(s2):
            currChar = s2[j]
            if currChar in count:
                count[currChar]-=1
                if count[currChar] == 0:
                    zeroCounter+=1
            if j-i+1 == len(s1):
                if zeroCounter == len(count):
                    return True
                if s2[i] in count:
                    if count[s2[i]] == 0:
                        zeroCounter-=1    
                    count[s2[i]]+=1
                i+=1
            j+=1
        return False
