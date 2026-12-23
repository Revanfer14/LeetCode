class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: list[int]) -> bool:
        heapq.heapify(asteroids)

        n = len(asteroids)

        while n > 0:
            n -= 1
            if mass >= asteroids[0]:
                mass += asteroids[0]
                heapq.heappop(asteroids)
            else:
                return False
        
        return True