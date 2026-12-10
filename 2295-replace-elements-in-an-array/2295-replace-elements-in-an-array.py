class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dictio = {}

        for i in range(len(nums)):
            dictio[nums[i]] = i

        dict_val = dictio.values()

        for old, new in operations:
            nums[dictio[old]] = new
            dictio[new] = dictio[old]

        return nums