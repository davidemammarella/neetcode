class Solution:
    def rob(self, nums: List[int]) -> int:
        max_=0
        n = len(nums)
        if n==1:
            return nums[0]
        if n==2:
            return max(nums[0], nums[1])

        dp = [0]*(n+2)

        for i in range(2, n+2):
            dp[i]=max(dp[i-1], nums[i-2]+dp[i-2])
        
        return max(dp[n], dp[n+1])