class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lights = Counter(bulbs)

        res = []

        for val,freq in lights.items():
            if freq % 2 != 0:
                res.append(val)

        res.sort()

        return res