class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        totalProduct = 1
        zeroCount = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                totalProduct *= nums[i]
            else:
                zeroCount += 1
        for i in range(len(nums)):
            if nums[i] == 0 and zeroCount == 1:
                output.append(totalProduct)
            elif nums[i] == 0 and zeroCount > 1:
                output.append(0)
            else:
                if zeroCount >= 1:
                    output.append(0)
                else:
                    output.append(totalProduct // nums[i])
        return output