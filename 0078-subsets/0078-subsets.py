class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        results = []
        curr = []

        def backtrack(index):
            if index >= len(nums):
                results.append(curr[:])
                return

            backtrack(index + 1)
            curr.append(nums[index])
            backtrack(index + 1)
            curr.pop()

        backtrack(0)

        return results