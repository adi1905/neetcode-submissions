class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}
        for string in strs:
            charArray = [0] * 26
            for char in string:
                idx = ord(char) - ord('a')
                charArray[idx]+=1
            key = tuple(charArray)
            count.setdefault(key, []).append(string)
        return list(count.values())
