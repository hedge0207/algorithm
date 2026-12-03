class Solution:
    def minimumDeletions(self, nums: list[int]) -> int:
        n = len(nums)
        min_, max_ = float("inf"), float("-inf")
        min_i, max_i = 0, 0
        for i in range(n):
            num = nums[i]
            if num < min_:
                min_ = num
                min_i = i
            if num > max_:
                max_ = num
                max_i = i

        ans1, ans2 = max(min_i, max_i) + 1, n - min(min_i, max_i)
        ans3 = min(min_i + 1 + n-max_i, max_i + 1 + n-min_i)
        return min(ans1, ans2, ans3)