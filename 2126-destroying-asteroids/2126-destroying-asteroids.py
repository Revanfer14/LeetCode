class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: list[int]) -> bool:
        heapq.heapify(asteroids)

        while asteroids:
            if mass >= asteroids[0]:
                mass += asteroids[0]
                heapq.heappop(asteroids)
            else:
                return False
        
        return True