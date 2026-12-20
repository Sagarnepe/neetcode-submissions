class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}
        for i, num in enumerate(nums):
            b= target-num

            if b in my_dict:
                return [my_dict[b], i]
            else:
                my_dict[num] = i