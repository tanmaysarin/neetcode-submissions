import collections
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                row = r//3
                col = c//3
                square = (row, col)
                cell = board[r][c]
                if cell != ".":
                    # check and add in row
                    if cell in rows[r]:
                        return False
                    else:
                        rows[r].add(cell)
                    
                    # check and add in col
                    if cell in cols[c]:
                        return False
                    else:
                        cols[c].add(cell)
                    
                    # check and add in square
                    if cell in squares[square]:
                        return False
                    else:
                        squares[square].add(cell)
        
        return True
