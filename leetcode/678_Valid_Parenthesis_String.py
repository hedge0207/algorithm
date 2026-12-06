class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        asterisks = []
        for i, char in enumerate(s):
            if char == "(":
                stack.append(i)
            elif char == ")":
                if len(stack) == 0:
                    if len(asterisks) == 0:
                        return False
                    asterisks.pop()
                else:
                    stack.pop()
            else:
                asterisks.append(i)
        if len(stack) > len(asterisks):
            return False
        j = 0
        for i in stack:
            if j == len(asterisks):
                return False
            if asterisks[j] > i:
                j += 1
            else:
                while asterisks[j] < i:
                    j += 1
                    if j == len(asterisks):
                        return False
                j += 1
        return True