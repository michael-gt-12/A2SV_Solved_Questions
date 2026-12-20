class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        answer = set()
        n = len(nums)
        nums.sort()
        for i in range(n-1):
            left = i + 1
            right = n - 1
            while left < right:
                if nums[left] + nums[right] == -(nums[i]):
                    answer.add(tuple([nums[i],nums[left],nums[right]]))
                    left += 1
                    right -= 1
                elif nums[left] + nums[right] > -(nums[i]):
                    right -= 1
                else:
                    left += 1

        result = []
        for item in answer:
            result.append(list(item))
        return result

        