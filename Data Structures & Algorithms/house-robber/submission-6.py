class Solution:
    def rob(self, nums: List[int]) -> int:
        # nums= [1,1,3,3]
                 
        # dp=   [0,0,0,0,0]

        n=len(nums)
        if n==0:
            return 0
        if n==1:
            return nums[0]
        
        dp=[0]*len(nums)

        for i in range(n):
            dp[i]=max(nums[i]+dp[i-2], dp[i-1])
        
        return max(dp[n-1], dp[n-2])
