class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows,cols,square = defaultdict(set),defaultdict(set),defaultdict(set)


        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                value = board[r][c]
                if value in rows[r] or value in cols[c] or value in square[(r//3,c//3)]:
                    return False
                rows[r].add(value)
                cols[c].add(value)
                square[(r//3,c//3)].add(value)
        
        return True