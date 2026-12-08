from collections import Counter
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        freq = Counter(nums)
        if len(nums) == len(freq):
            return False
        else:
            return True
        
        