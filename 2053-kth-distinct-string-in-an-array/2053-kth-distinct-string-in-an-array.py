class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distinct = []

        dict_arr = Counter(arr)

        for i,s in dict_arr.items():
            if s == 1:
                distinct.append(i)

        if len(distinct) < k:
            return ""
        else:
            return distinct[k-1]
