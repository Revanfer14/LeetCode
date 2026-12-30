class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = ""

        for n in digits:
            num += str(n)

        res = int(num)

        res += 1

        result = []

        for n in str(res):
            result.append(int(n))
                
        return result