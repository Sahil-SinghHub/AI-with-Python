from pyamaze import maze, agent
from collections import deque

# BFS Algorithm
def bfs(m):
    start = (m.rows, m.cols)
    queue = deque([start])
    visited = {start: None}   # store parents
    traversal_order = []      # record full BFS order
    
    while queue:
        cell = queue.popleft()
        traversal_order.append(cell)   # log visited cell
        
        # explore all 4 directions
        for direction in 'ESNW':
            if m.maze_map[cell][direction]:
                if direction == 'E':
                    nextCell = (cell[0], cell[1]+1)
                elif direction == 'W':
                    nextCell = (cell[0], cell[1]-1)
                elif direction == 'N':
                    nextCell = (cell[0]-1, cell[1])
                elif direction == 'S':
                    nextCell = (cell[0]+1, cell[1])
                
                if nextCell not in visited:
                    queue.append(nextCell)
                    visited[nextCell] = cell
    
    # Reconstruct path from (1,1) back to start
    path = {}
    if (1,1) in visited:   # only if goal was reached
        cell = (1,1)
        while cell != start:
            path[visited[cell]] = cell
            cell = visited[cell]
    
    return path, traversal_order


# Main
if __name__ == "__main__":
    size = int(input("Enter the size of maze: "))
    m = maze(size, size)
    m.CreateMaze(saveMaze=True)          # generate random maze
    
    path, traversal = bfs(m)
    
    # Print traversal order in console
    print("BFS Traversal Order:")
    print(traversal)
    
    # Show agent moving along shortest path
    a = agent(m, shape="arrow", footprints=True)
    m.tracePath({a: path})
    m.run()