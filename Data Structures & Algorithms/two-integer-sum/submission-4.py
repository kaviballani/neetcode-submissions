class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # return two separate indices whose values sum up to target
        sums = []
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return[seen[target - n], i]
            seen[n] = i


        


        