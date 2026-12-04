class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # return two separate indices whose values sum up to target
        sums = []
        # seen is a dictionary of value to index
        seen = {}
        # enumerate creates a dictionary with index to value
        for i, n in enumerate(nums):
            if target - n in seen: #if we have seen this value
                return[seen[target - n], i]  # return a list containing its index and our current index
            seen[n] = i #map this value to its index in the seen dictionary
    # god i got more confused at this than i should have


        


        