class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.strip()
        new_str = ""
        for char in s:
            if char.isalnum():
                new_str+=char
        left=0
        right = len(new_str) - 1
        while left < right:
            if new_str[left].lower()!=new_str[right].lower():
                return False
            left+=1
            right-=1
        return True
        