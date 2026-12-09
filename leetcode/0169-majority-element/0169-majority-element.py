from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # uses O(n) time but the space is also O(n)
        # freq = Counter(nums)
        # for key in freq.keys():
        #     if freq[key] >= len(nums) / 2:
        #         return key

        # uses O(n) time and O(1) space
        candidate = None
        count = 0
        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1 
            else:
                count -= 1

        return candidate

        