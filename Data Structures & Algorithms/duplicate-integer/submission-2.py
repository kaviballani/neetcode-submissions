class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # sets remove duplicates
        return len(set(nums)) != len(nums)