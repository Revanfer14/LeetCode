class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        result = []
        dict_res = {}

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l, r = i+1, len(nums) - 1

            while l < r:
                curr = nums[i] + nums[l] + nums[r]

                if curr > 0:
                    r -= 1
                elif curr < 0:
                    l += 1
                else:
                    res = [nums[i], nums[l], nums[r]]
                    l += 1
                    res.sort()

                    if res in dict_res.values():
                        continue

                    result.append(res)
                    dict_res[i] = res

        return result
            

