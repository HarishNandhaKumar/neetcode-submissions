class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = defaultdict(int)
        longest = 0

        for num in nums:
            if res[num] == 0:
                left_length = res[num-1]
                right_length = res[num+1]
                current = left_length + 1 + right_length

                res[num] = current

                res[num - left_length] = current
                res[num + right_length] = current
                longest = max(longest, res[num])
        
        return longest