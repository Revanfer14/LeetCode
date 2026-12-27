class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        stone = Counter(stones)
        jew = []

        for a in jewels:
            jew.append(a)

        res = 0

        for s in stones:
            if s in jew:
                res += 1

        return res