class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i,num in enumerate(nums):
            temp = target - num
            if temp in seen:
                return [seen[temp],i]
            seen[num] = i

        