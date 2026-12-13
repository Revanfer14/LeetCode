class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sums = nums[:k]
        maxSums = max((float('-inf')), sum(sums))

        curr = sum(sums)

        for i in range(k, len(nums)):
            curr += nums[i] - nums[i-k]
            maxSums = max(maxSums, curr)

        return maxSums / k