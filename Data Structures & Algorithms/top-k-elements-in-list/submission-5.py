class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_={}

        for i in range(len(nums)):
            if nums[i] not in dict_:
                dict_[nums[i]]=0
            dict_[nums[i]]+=1
        
        heap=[]
        for value, frequency in dict_.items():
            heap.append((-frequency, value))
        
        heapq.heapify(heap)

        res = []
        while k > 0:
            res.append(heapq.heappop(heap)[1])
            k-=1
        
        return res