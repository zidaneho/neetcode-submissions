class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        subarray_size = 0
        subarrays = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                subarray_size += 1
            else:
                subarrays += subarray_size * (subarray_size + 1) // 2
                subarray_size = 0
        subarrays += subarray_size * (subarray_size + 1) // 2
        return subarrays
        