class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums) + 1
        prefix=[1]*n
        suffix=[1]*n
        output=[0]*len(nums)

        for i in range(len(nums)):
            prefix[i+1]=nums[i]*prefix[i]
            suffix[i+1]=nums[len(nums)-1-i]*suffix[i]
        
        for i in range(len(nums)):
            output[i]=prefix[i]*suffix[len(nums)-1-i]
        
        return output