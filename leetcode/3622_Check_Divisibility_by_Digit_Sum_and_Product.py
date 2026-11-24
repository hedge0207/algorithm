class Solution:
    def checkDivisibility(self, n: int) -> bool:
        sum_ = 0
        product = 1
        for digit in list(map(int, str(n))):
            sum_ += digit
            product *= digit
        return n % (product + sum_) == 0