class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        for each in matrix:
            left = 0
            right = len(each) - 1

            while left <= right:
                mid = (left + right)//2

                if each[mid] == target:
                    return True
                
                if each[mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1
        
        return False