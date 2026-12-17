class Solution:
    def isValid(self, s: str) -> bool:
        lookup = {
            '}' : '{',
            ')' : '(',
            ']' : '['
        }
        stack = []
        for char in s:
            if char == '{' or char == '(' or char == '[':
                stack.append(char)
            else:
                val = lookup[char]
                if stack:
                    if stack[-1]!=val:
                        return False
                    else:
                        stack.pop()
                else:
                    return False
                    
                
        if stack:
            return False
        return True


        
        