class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        index = defaultdict(int)
        for i, num in enumerate(nums):
            res = target - num
            if res not in index:
                index[num] = i
            else:
                return [index[res], i]