class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        runningProduct = 1
        for i in range(len(nums)):
            output[i] = runningProduct
            runningProduct *= nums[i]
        runningProduct = 1
        for i in range(len(nums)-1,-1,-1):
            output[i] *= runningProduct
            runningProduct *= nums[i]
        
        return output