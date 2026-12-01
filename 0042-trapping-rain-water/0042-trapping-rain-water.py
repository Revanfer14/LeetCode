class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, 0
        n = len(height)
        left_max, right_max = [], []
        res = 0
            
        for i in range(n):
            left_max.append(left)

            left = max(left, height[i])

        for j in range(n-1, -1, -1):
            right = max(right, height[j])
            
            right_max.append(right)

        right_max.reverse()

        for i in range(n):
            pot = min(left_max[i], right_max[i])

            res += max(0, pot - height[i])

        return res