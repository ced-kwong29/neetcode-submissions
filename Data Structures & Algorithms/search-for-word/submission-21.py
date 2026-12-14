class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row, col = len(board), len(board[0])
        end = len(word)


        def dfs(r, c, ndx, seen):
            if board[r][c] != word[ndx] or (r,c) in seen:
                return False

            seen.add((r, c))
            if ndx + 1 == end:
                return True

            for vert, hori in {(1, 0), (-1, 0), (0, 1), (0, -1)}:
                newR, newC = r + vert, c + hori
                if 0 <= newR < row and 0 <= newC < col and dfs(newR, newC, ndx + 1, seen):
                    return True
            seen.remove((r, c))

            return False


        
        for r in range(row):
            for c in range(col):
                if dfs(r, c, 0, set()):
                    return True
        return False