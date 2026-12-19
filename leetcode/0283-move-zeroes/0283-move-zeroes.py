class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pointer = 0
        seeker = 0
        while seeker < len(nums):
            if nums[seeker] != 0:
                temp = nums[pointer]
                nums[pointer] = nums[seeker]
                nums[seeker] = temp
                pointer += 1
            seeker += 1
        
        