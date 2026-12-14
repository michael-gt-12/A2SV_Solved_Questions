class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        count = 0

        unique = set(nums)
        for item in unique:
            current = item
            if current - 1 not in unique:
                length = 1
                while current + 1 in unique:
                    current += 1
                    length += 1
                count = max(count,length)
        return count
                
            
        