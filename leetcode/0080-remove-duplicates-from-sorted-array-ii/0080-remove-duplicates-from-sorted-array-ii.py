class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # If length of the array is less than or equal to 2 then the array has two elements which can be the same or different but in both cases the return will be the length of the array
        if len(nums) <= 2:
            return len(nums)

# the placeholder and the seeker start from 2 then we compare the seeker with the placeholder - 2 if it is different then it is a unique number but if it is equal the it is occurring the third time so we don't have to increment placeholder
        placeholder = 2
        for seeker in range(2,len(nums)):
            if nums[seeker] != nums[placeholder - 2]:
                nums[placeholder] = nums[seeker]
                placeholder += 1

        return placeholder

