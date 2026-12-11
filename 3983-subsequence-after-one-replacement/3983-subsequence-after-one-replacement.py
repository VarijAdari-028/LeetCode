class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:  # match your starter method name
        m, n = len(s), len(t)
        INF = n + 1

        # pre[i]: chars of t consumed after matching s[:i] greedily from the left
        pre = [INF] * (m + 1)
        pre[0] = 0
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            j += 1
            pre[i + 1] = j

        # suf[i]: latest index p such that s[i:] matches inside t[p:], greedily from the right
        suf = [-1] * (m + 1)
        suf[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        for i in range(m):
            if pre[i] < INF and suf[i + 1] >= 0 and pre[i] < suf[i + 1]:
                return True

        return pre[m] < INF  # already a subsequence, no replacement needed