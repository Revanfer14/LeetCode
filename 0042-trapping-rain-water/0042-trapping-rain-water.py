class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, 0
        n = len(height)
        left_max, right_max = [0] * n, [0] * n
        res = 0

        if n < 1:
            return 0

        for i in range(n):
            j = -i -1
            
            left_max[i] = left
            right_max[j] = right

            left = max(left, height[i])
            right = max(right, height[j])
            
        for i in range(n):
            pot = min(left_max[i], right_max[i])
            
            res += max(0, pot - height[i])

        return res