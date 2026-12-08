class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left = 0
        target = 0
        for target in range(3):
            right = left
            while right < len(nums):
                if nums[right] == target:
                    temp = nums[left]
                    nums[left] = nums[right]
                    nums[right] = temp
                    left += 1
                right += 1
           

        