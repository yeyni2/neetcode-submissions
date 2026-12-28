from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen_cord = set()
        island_cnt = 0
        island_q = deque()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) in seen_cord or  grid[r][c] == "0":
                    continue 

                island_cnt += 1
                seen_cord.add((r,c))
                island_q.append((r,c))

                while island_q:
                    land = island_q.popleft()

                    for location in self.get_non_zero_neighbors(land, grid):
                        if location not in seen_cord:
                            island_q.append(location)
                            seen_cord.add(location)

        return island_cnt               
                
                
    def get_non_zero_neighbors(self, location: tuple, grid: List[List[str]]):
        r, c = location
        neighbors = []

        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                if grid[nr][nc] != "0":
                    neighbors.append((nr, nc))
    
        return neighbors