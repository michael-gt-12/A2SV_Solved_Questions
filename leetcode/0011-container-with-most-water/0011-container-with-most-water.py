# class Solution:
#     def maxArea(self, height: list[int]) -> int:
#         answer = float("-inf")
#         n = len(height)
#         for i in range(n-1):
#             left = i + 1
#             while left < n:
#                 if height[left] <= height[i]:
#                     answer = max(answer,(left - i) * (height[left]))
#                     left += 1
#                 else:
#                     answer = max(answer, (left - i) * height[i])
#                     left += 1
#         return answer

class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        answer = 0

        while left < right:
            width = right - left
            current_height = min(height[left], height[right])
            answer = max(answer, width * current_height)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return answer

        