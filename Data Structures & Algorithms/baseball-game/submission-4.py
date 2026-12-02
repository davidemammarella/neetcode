class Solution:
    def calPoints(self, operations: List[str]) -> int:
        lifo=[]

        for i in range(len(operations)):
            if "+" == operations[i]:
                lifo.append(lifo[-1]+lifo[-2])
            elif "D" == operations[i]:
                lifo.append(lifo[-1]*2)
            elif "C" == operations[i]:
                lifo.pop()
            else:
                lifo.append(int(operations[i]))
        
        return sum(lifo)