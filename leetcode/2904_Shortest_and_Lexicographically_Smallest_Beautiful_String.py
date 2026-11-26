class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        st = 0
        num_one = 0
        ans = ""
        for ed in range(len(s)):
            if s[ed] == "1":
                num_one += 1

            while st <= ed and num_one >= k:
                if num_one == k:
                    if len(ans) == 0:
                        ans = s[st:ed+1]
                    else:
                        if len(ans) > ed-st+1 or (len(ans)==ed-st+1 and ans > s[st:ed+1]):
                            ans = s[st:ed+1]
                if s[st] == "1":
                    if num_one == k:
                        break
                    num_one -= 1
                st += 1
        return ans