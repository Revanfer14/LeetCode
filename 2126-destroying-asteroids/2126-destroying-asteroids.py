class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: list[int]) -> bool:
        
        asteroids.sort()

        for a in asteroids:
            if mass >= a:
                mass += a
            else:
                return False

        return True

        # heapq.heapify(asteroids)

        # while asteroids:
        #     if mass >= asteroids[0]:
        #         mass += asteroids[0]
        #         heapq.heappop(asteroids)
        #     else:
        #         return False
        
        # return True