class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        curr = []

        def backtrack():
            if len(curr) == len(nums):
                result.append(curr[:])
                return

            for n in nums:
                if n in curr:
                    continue

                curr.append(n)
                backtrack()
                curr.pop()

        backtrack()

        return result
    