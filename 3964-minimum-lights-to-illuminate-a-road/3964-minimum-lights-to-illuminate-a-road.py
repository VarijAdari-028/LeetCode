class Solution:
    def minLights(self, lights: List[int]) -> int:  # match your starter method name
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1
                i += 3   # a new bulb at i+1 covers i, i+1, i+2
        return ans