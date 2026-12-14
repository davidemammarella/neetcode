class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_={}

        for num in nums:
            if num not in hash_:
                hash_[num]=0
            hash_[num]+=1
        
        heap=[]
        for key, freq in hash_.items():
            heapq.heappush(heap, (freq, key))
            if len(heap)>k:
                heapq.heappop(heap)
        
        res=[]
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res