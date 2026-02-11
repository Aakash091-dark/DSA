def isValidSudoku(board: list[list[str]]) -> bool:
    seen = set()

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue
            
            if ((val, r) in seen or            # same row
                (val, c + 10) in seen or       # same column
                (val, (r//3, c//3)) in seen):  # same 3x3 block
                return False

            seen.add((val, r))
            seen.add((val, c + 10))
            seen.add((val, (r//3, c//3)))
    
    return True

board = [["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]

print(isValidSudoku(board))