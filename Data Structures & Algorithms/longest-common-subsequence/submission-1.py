class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for _ in range(len(text2))] for _ in range(len(text1))]
       
        for i in range(len(dp)):
            for j in range(len(dp[i])):
                top = dp[i-1][j] if i - 1 >= 0 else 0
                left = dp[i][j-1] if j - 1 >= 0 else 0
                topleft= dp[i-1][j-1] if j -1 >= 0 and i-1 >=0 else 0
                match = 1 if text1[i] == text2[j] else 0
                dp[i][j] = max(topleft+match, top,left)
        return dp[-1][-1]

                