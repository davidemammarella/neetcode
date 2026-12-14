class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)+1

        if n<=2:
            return 0

        dp=[0]*n

        for i in range(2, n):
            dp[i]=min(cost[i-2] + dp[i-2], cost[i-1]+dp[i-1])
        
        return dp[-1]

