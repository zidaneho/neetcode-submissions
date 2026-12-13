class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        for z in range(len(nums)-2):
            if nums[z] > 0:
                break
            if z > 0 and nums[z] == nums[z-1]:
                continue
            x = z+1
            y = len(nums)-1
            while x < y:
                s = nums[x]+nums[y]+nums[z]
                if s == 0:
                    res.append([nums[x],nums[y],nums[z]])
                    x += 1
                    y-=1
                    while x < y and nums[x] == nums[x-1]:
                        x += 1
                elif s < 0:
                    x += 1
                else:
                    y -= 1
        return res
            
