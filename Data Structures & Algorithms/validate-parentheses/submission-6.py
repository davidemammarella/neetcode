class Solution:
    def isValid(self, s: str) -> bool:
        par={"}":"{", "]":"[", ")":"("}
        lifo=[]

        for i in range(len(s)):
            if lifo and s[i] in par and par[s[i]]==lifo[-1]:
                lifo.pop()
            else:
                lifo.append(s[i])
        
        return len(lifo)==0
            