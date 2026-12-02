class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority=len(nums)//2
        count = {}

        for i in range(len(nums)):
            if nums[i] not in count:
                count[nums[i]]=0
            count[nums[i]]+=1
            if count[nums[i]]>majority:
                return nums[i]