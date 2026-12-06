class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        ans = []
        for num in nums:
            ans += list(map(int, list(str(num))))
        return ans