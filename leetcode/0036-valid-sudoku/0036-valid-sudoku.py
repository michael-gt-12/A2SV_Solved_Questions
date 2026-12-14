from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                # this is the formula used to find to which boxes the number belongs to, the r // 3 and c // 3 are used to find the the row and the col of in which the number belongs to when we shift the indexes by three since the box is 3 * 3 and the *3 is used to change the number from a vector( x,y) to an integer that is between 0 and 8 inclusively
                board_index = ((r//3) * 3 + (c//3))

                if val in rows[r] or val in cols[c] or val in boxes[board_index]:
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                boxes[board_index].add(val)

        return True



        


        