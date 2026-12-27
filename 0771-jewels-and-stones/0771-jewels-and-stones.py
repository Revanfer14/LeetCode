class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jew = list(jewels)

        res = 0

        for s in stones:
            if s in jew:
                res += 1

        return res