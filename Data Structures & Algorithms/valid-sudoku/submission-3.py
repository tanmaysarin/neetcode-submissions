import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                
                square = (r // 3, c // 3)
                
                # Single conditional check
                if (cell in rows[r] or 
                    cell in cols[c] or 
                    cell in squares[square]):
                    return False
                
                # If it passes, add to all three
                rows[r].add(cell)
                cols[c].add(cell)
                squares[square].add(cell)
                
        return True