class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        temps = [0] * n

        stack = []

        for i in range(n):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                j = stack.pop()
                temps[j] = i - j
            stack.append(i)

        # Brute Force -> Time Limit
        # for i in range(n):
        #     for j in range(i+1, n):
        #         if temperatures[j] > temperatures[i]:
        #             temps[i] = j-i
        #             break



        return temps