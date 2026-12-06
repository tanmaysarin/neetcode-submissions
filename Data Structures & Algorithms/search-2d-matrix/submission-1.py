class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        full = []

        for arr in matrix:
            full += arr

        low, high = 0, len(full)-1

        while low <= high:
            mid = (low+high)//2

            if full[mid] == target:
                return True
            elif full[mid] > target:
                high = mid-1
            elif full[mid] < target:
                low = mid+1
        
        return False