class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i in ["+", "-", "*", "/"]:

                b = stack.pop()
                a = stack.pop()
                if i == "+":
                    result = a + b
                elif i == "-":
                    result = a - b
                elif i == "*":
                    result = a * b
                else:
                    result = int(a / b)

                stack.append(result)
            else:
                # convert to int before appending
                stack.append(int(i))
        return stack.pop()
