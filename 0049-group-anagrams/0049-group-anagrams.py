class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}

        result = []

        for s in strs:
            sort = tuple(sorted(s))

            if sort not in anagrams:
                anagrams[sort] = [s]
            else:
                anagrams[sort].append(s)

        for v in anagrams.values():
            result.append(v)

        return result