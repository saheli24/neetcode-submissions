class Solution:
    def isValid(self, s: str) -> bool:
        dictt = {
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }

        stack = []

#use in range for ints not string
        for i in s:
            if i in dictt.values():
                stack.append(i)
            
            elif i in dictt.keys():
                if not stack:
                    return False

                t = stack.pop()
                if dictt[i] != t:
                    return False
        return len(stack) == 0 

