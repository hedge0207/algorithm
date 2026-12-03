import math

class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans = [1] * len(seq)
        max_depth = 0
        stack = []
        for i in range(len(seq)):
            parentheses = seq[i]
            if parentheses == "(":
                stack.append(i)
            else:
                max_depth = max(max_depth, math.ceil(len(stack) / 2))
                if len(stack) <= max_depth:
                    ans[stack.pop()], ans[i] = 0, 0
                else:
                    stack.pop()
        return ans