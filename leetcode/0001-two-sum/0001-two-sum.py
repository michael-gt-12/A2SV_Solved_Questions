class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # this approach is a O(n^2)
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]

        # the second approach
        # we can not sort it because if we sort it we lose the order which means the indicies

        mapping = {}
        for i in range(len(nums)):
            value = target - nums[i]
            if value in mapping:
                return [i,mapping[value]]
            else:
                mapping[nums[i]] = i
        



        
        