class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        found = False
        # array was originally sorted in ascending order
        # case 1 --> array has been rotated n times, leaving us with original array
        # in this case, the first element is always the minimum
        while True:
            n = len(nums)
            if nums[0] <= nums[-1]:
                return nums[0]
        # it takes n/2 rotations to get 'min' to the second half of the array
        # we split the array to give ourselves a smaller search space
        # case 2 --> rotation less than n/2 times, min must be in first half of array 
        # to know if rotation occurred less than n/2 times, we check to see if the middle element is larger or smaller than the last
            elif nums[n//2] < nums[-1]:
                # slice nums to only include the first half of the array
                nums = nums[0 : (n//2 + 1)]
            else:
                nums = nums[n//2: n]
                





        