class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1

        currMax = 0
        curr = 0

        while l < r:
            print(l)
            print(r)
            curr = abs(l-r) * min(height[l], height[r])
            currMax = max(curr, currMax)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return currMax