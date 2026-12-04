class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # return two separate indices whose values sum up to target
        sums = []
        for i in range(len(nums)):
            j = target - nums[i]
            nums[i] = None
            if j in nums:
                return [i, nums.index(j)]
        


        