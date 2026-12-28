class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_by_num={}

        for num in nums:
            if num not in freq_by_num:
                freq_by_num[num]=0
            freq_by_num[num] += 1
        
        heap = []
        for num, freq in freq_by_num.items():
            heap.append((-freq, num))
        
        heapq.heapify(heap)
        out = []

        while k > 0:
            _, num = heapq.heappop(heap)
            out.append(num)
            k -= 1
        
        return out