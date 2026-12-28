class Solution:
    def maxProduct(self, nums: List[int]) -> int:  # match your starter method name
        M = 10**5
        first = second = 0  # two largest absolute values
        for x in nums:
            v = abs(x)
            if v > first:
                first, second = v, first
            elif v > second:
                second = v
        return first * second * M