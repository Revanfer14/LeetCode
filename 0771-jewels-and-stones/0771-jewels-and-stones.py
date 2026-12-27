class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        stone = Counter(stones)
        jew = []

        for a in jewels:
            jew.append(a)

        res = 0

        for i, s in stone.items():
            if i in jew:
                res += s

        return res