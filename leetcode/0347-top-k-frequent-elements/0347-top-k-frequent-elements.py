from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # this approach uses a time complexity of O(nlogn0 because of the sort
        # freq = Counter(nums)
        # freq = dict(sorted(freq.items(), key = lambda item:item[1], reverse = True))

        # answer = []
        # for item in freq.items():
        #     if k > 0:
        #         answer.append(item[0])
        #         k -= 1
        #     else:
        #         break
        # return answer

        # this approach uses a time complexity of O(n)

        freq = Counter(nums)

        bucket = [[] for _ in range(len(nums)+1)]
        for num,count in freq.items():
            bucket[count].append(num)

        answer = []
        for i in range(len(nums),0,-1):
            for num in bucket[i]:
                answer.append(num)
                if len(answer) == k:
                    return answer



        