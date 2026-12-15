class Solution:
    def mySqrt(self, x: int) -> int:
        # x = 13
        # R>0, L=0, R=13, M=6, MM=36
        # R>0, L=0, R=5, M=2, MM=4
        # R>0, L=3, R=5, M=4, MM=16
        # R>0, L=3, R=4, M=3, MM=9
        # R>0, L=4, R=4, M=3, MM=9

        L=0
        R=x

        while L<=R:
            M=(L+R)//2
            MM=M*M
            if MM > x:
                R=M-1
            elif MM < x:
                L=M+1
            else:
                return M
        
        return R
