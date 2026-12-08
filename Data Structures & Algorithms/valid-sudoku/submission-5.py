class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            for a in range(len(board)):
                rowlist = []
                for b in range(len(board[a])):
                    if board[a][b] != ".":
                        rowlist.append(board[a][b])
                if len(rowlist) != len(set(rowlist)):
                    return False

            for a in range(len(board[a])):
                columnlist = []
                for b in range(len(board)):
                    if board[b][a] != ".":
                        columnlist.append(board[b][a])
                if len(columnlist) != len(set(columnlist)):
                    return False

        m = 0
        n = 3
        g = 0
        h = 3
        for i in range(3):
            for j in range(3):
                list = []
                for a in range(m, n):
                    for b in range(g, h):
                        print(a)
                        print(b)
                        if board[a][b] != ".":
                            list.append(board[a][b])
                    if len(list) != len(set(list)):
                        return False
                g += 3
                h += 3
            g = 0
            h = 3
            m += 3
            n += 3

        return True