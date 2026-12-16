class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        # DFS to identify first island (label 1 -> 2)
        queue = deque()
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if (0 <= r < rows) and (0 <= c < cols) and (grid[r][c] == 1):
                grid[r][c] = 2
                queue.append((r, c))
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    dfs(nr, nc)
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    dfs(i, j)
                    break # this only exits the inner loop
            if queue: # so need this to exit the outer loop as well
                break

        # Multi-source BFS
        dist = 0
        while queue:
            size = len(queue)
            for i in range(size):
                r, c = queue.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows) and (0 <= nc < cols):
                        if grid[nr][nc] == 0:
                            grid[nr][nc] = 2
                            queue.append((nr, nc))
                        if grid[nr][nc] == 1:
                            return dist
            dist += 1
        




