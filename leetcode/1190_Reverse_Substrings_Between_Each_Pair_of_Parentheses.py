class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        mapping = [-1] * len(s)
        for i in range(len(s)):
            if s[i] == "(":
                stack.append(i)
            elif s[i] == ")":
                j = stack.pop()
                mapping[i] = j
                mapping[j] = i

        ans = ""
        direction, i = 1, 0
        while i < len(s):
            if s[i] not in ["(", ")"]:
                ans += s[i]
            else:
                i = mapping[i]
                direction = -direction

            i += direction
        return ans