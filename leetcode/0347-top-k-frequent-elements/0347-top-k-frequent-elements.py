from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = Counter(nums)
        freq = dict(sorted(freq.items(), key = lambda item:item[1], reverse = True))

        answer = []
        for item in freq.items():
            if k > 0:
                answer.append(item[0])
                k -= 1
            else:
                break
        return answer


        