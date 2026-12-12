class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        path = set()

        def dfs(r, c, i):
            if i == len(word):
                return True
            
            if r not in range(rows) or c not in range(cols) or (r, c) in path or board[r][c] != word[i]:
                return False

            path.add((r, c))
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if dfs(nr, nc, i + 1):
                    return True
            
            path.remove((r, c))
            return False
            

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        
        return False

# (m, n): board dimensions, L: length of word
# Time: O(mn * 4^L), there are mn possible starting cells, each DFS is O(4^L)
# Space: O(L), recursion stack and path both have O(L) space
            
        
