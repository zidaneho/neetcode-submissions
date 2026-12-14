class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # before iterating, gather a window that is at least target, with end index at k
        # iterate array from index k+1 to end of arr, adding a new number, then deciding via while loop if we should add left
        windowSum = 0
        k = 0
        left = 0
        while windowSum < target and k < len(nums):
            windowSum += nums[k]
            while windowSum - nums[left] >= target:
                print(windowSum)
                windowSum -= nums[left]
                left += 1
            k += 1
        
        if windowSum < target:
            return 0
        minLen = k - left
        
        for right in range(k, len(nums)):
            windowSum += nums[right]
            while windowSum - nums[left] >= target:
                windowSum -= nums[left]
                left += 1
            
            minLen = min(right - left + 1,minLen)
        return minLen
