class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        store = set(nums)
        if len(store) != len(nums):
            return True
        else:
            return False
        