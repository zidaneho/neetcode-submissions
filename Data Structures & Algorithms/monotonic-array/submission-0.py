class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        isIncreasing = True
        isDecreasing = True
        for i in range(1,len(nums)):
            if nums[i-1] < nums[i]:
                isDecreasing = False
            if nums[i-1] > nums[i]:
                isIncreasing=False
        return isIncreasing or isDecreasing 