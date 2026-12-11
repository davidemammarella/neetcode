class Solution:
    def mySqrt(self, x: int) -> int:
        if x==0:
            return 0
        
        L, R=0, x

        while L<=R:
            M=(L+R)//2
            if M*M<=x:
                L=M+1
            else:
                R=M-1

        return R