class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_={}

        for i in range(len(nums)):
            if nums[i] not in hash_:
                hash_[nums[i]]=0
            hash_[nums[i]]-=1
        
        order=[]

        for element, freq in hash_.items():
            heapq.heappush(order, (freq, element))
        
        res=[]
        while k>0:
            freq, element = heapq.heappop(order)
            res.append(element)
            k-=1
        
        return res