class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in board:
            lst = [val for val in r if val.isdigit()]
            if len(set(lst)) != len(lst):
                return False
        
        for c in range(len(board)):
            lst = [board[r][c] for r in range(len(board)) if board[r][c].isdigit()]
            if len(set(lst)) != len(lst):
                return False

        for br in range(0, 9, 3):
            for bc in range(0, 9, 3):
                lst = [board[r][c] 
                    for r in range(br, br + 3) 
                    for c in range(bc, bc + 3)
                    if board[r][c].isdigit()]

                if len(set(lst)) != len(lst):
                    return False

        return True