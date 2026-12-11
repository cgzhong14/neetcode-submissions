class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if row[0] <= target <= row[-1]:
                return self.binarySearch(row,target)
        return False
    
    def binarySearch(self,row, target):
        l = 0
        r = len(row) - 1
        while l <= r:
            mid = (l+r) // 2
            if row[mid] < target:
                l = mid + 1
            elif row[mid] > target:
                r = mid - 1
            else:
                return True
        return False 