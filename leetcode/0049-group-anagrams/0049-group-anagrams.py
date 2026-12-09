from collections import Counter
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}
        for word in strs:
            check = str(sorted(word))
            if check in anagrams:
                anagrams[check].append(word)
            else:
                anagrams[check] = [word]

        results = []
        for value in anagrams.values():
            results.append(value)
        return results

        