class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers = set()

        for each in nums:
            if each in numbers:
                return True
            else:
                numbers.add(each)
        
        return False