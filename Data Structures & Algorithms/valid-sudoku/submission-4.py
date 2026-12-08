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
        for i in range(3):
            list = []
            for a in range(m, n):
                for b in range(0, 3):
                    if board[a][b] != ".":
                        list.append(board[a][b])
                if len(list) != len(set(list)):
                    return False
            list = []
            for a in range(m, n):
                for b in range(3, 6):
                    if board[a][b] != ".":
                        list.append(board[a][b])
                if len(list) != len(set(list)):
                    return False
            list = []
            for a in range(m, n):
                for b in range(6, 9):
                    if board[a][b] != ".":
                        list.append(board[a][b])
                if len(list) != len(set(list)):
                    return False

            m += 3
            n += 3

        return True