from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0
        minutes = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r,c))
        
        while queue and fresh > 0:
            level_size = len(queue)
            for i in range(level_size):
                r, c = queue.popleft()
                if r - 1 >= 0 and grid[r - 1][c] == 1:
                    queue.append((r - 1, c))
                    grid[r - 1][c] = 2
                    fresh -= 1
                if r + 1 < rows and grid[r + 1][c] == 1:
                    queue.append((r + 1, c))
                    grid[r + 1][c] = 2
                    fresh -= 1
                if c - 1 >= 0 and grid[r][c - 1] == 1:
                    queue.append((r, c - 1))
                    grid[r][c - 1] = 2
                    fresh -= 1
                if c + 1 < cols and grid[r][c + 1] == 1:
                    queue.append((r, c + 1))
                    grid[r][c + 1] = 2
                    fresh -= 1
            minutes += 1

        return minutes if fresh == 0 else -1


        