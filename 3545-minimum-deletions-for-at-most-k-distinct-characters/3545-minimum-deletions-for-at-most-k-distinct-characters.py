class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        heap = list(Counter(s).values())
        heapq.heapify(heap)

        res = 0

        while len(heap) > k:
            res += heapq.heappop(heap)

        return res