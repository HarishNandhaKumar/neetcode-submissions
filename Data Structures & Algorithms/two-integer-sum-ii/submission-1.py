class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        num1, num2 = 0, len(numbers)-1

        while num1 < num2:
            sum = numbers[num1] + numbers[num2]
            if sum > target:
                num2 -= 1
            elif sum < target:
                num1 += 1
            else:
                return [num1+1, num2+1]
        return []