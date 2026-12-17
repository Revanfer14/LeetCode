class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict_anagrams = defaultdict(list)

        result = []

        for s in strs:
            sort = tuple(sorted(s))
            dict_anagrams[sort].append(s)

        for v in dict_anagrams.values():
            result.append(v)

        return result