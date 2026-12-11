class Solution:
    def tribonacci(self, n: int) -> int:
        state={}

        # n = 3
        def dp(n):
            if n ==0:
                return 0
            if n<=2:
                return 1
            
            if n in state:
                return state[n]
            
            state[n]=dp(n-3)+dp(n-2)+dp(n-1) # 3 = dp(0) + dp(1) + dp(2)
            return state[n]
        
        return dp(n)

                