class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # the time complexity is O(n) and the space complexity is O(1)
        # the algorithms calculates the prefix product and then the suffix product after that it multiplies the suffix and the prefix to get the result
        n = len(nums)
        result = [1] * n

        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix = prefix * nums[i]

        suffix = 1
        for i in range(n-1,-1,-1):
            result[i] = result[i] * suffix
            suffix = suffix * nums[i]
        
        return result
        