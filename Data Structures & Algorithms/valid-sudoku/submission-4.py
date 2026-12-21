class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row, col, sqr = defaultdict(set), defaultdict(set), defaultdict(set)
        for i in range(len(board)):
            for j in range(len(board[0])):
                cur = board[i][j]
                if cur == ".":
                    continue
                if cur in row[i] or cur in col[j] or cur in sqr[(i//3,j//3)]:
                    return False
                row[i].add(cur)
                col[j].add(cur)
                sqr[(i//3,j//3)].add(cur)
        return True