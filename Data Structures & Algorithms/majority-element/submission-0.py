class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counts = {}
        majority = len(nums) // 2

        for i, num in enumerate(nums):
            if num not in counts:
                counts[num]=0
            counts[num] += 1
            if counts[num] > majority:
                return num