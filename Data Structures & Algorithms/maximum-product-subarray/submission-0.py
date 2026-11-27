class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res_max = [0] * len(nums)
        res_min = [0] * len(nums)

        res_max[0] = nums[0]
        res_min[0] = nums[0]
        
        res = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            res_max[i] = max(num, num * res_max[i-1], num * res_min[i-1])
            res_min[i] = min(num, num * res_max[i-1], num * res_min[i-1])

            res = max(res, res_max[i])
        
        return res