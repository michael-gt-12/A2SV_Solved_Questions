class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        boats = 0
        people.sort()
        right = len(people) - 1
        left = 0
        while left <= right:
            if people[right] + people[left] > limit:
                boats += 1
                right -= 1
            elif people[right] + people[left] <= limit:
                left += 1
                right -= 1
                boats += 1
        return boats
        