class Solution:
    def isPalindrome(self, s: str) -> bool:
        pal=[]
        for c in s:
            if c.isalnum():
                pal.append(c.lower())
        
        for i in range(len(pal)):
            if pal[i]!=pal[len(pal)-1-i]:
                return False
        
        return True