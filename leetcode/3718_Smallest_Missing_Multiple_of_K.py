class Solution:
    def missingMultiple(self, nums: list[int], k: int) -> int:
        nums = set(nums)
        i = 1
        ans = i * k
        while ans in nums:
            i += 1
            ans = i * k
        return ans