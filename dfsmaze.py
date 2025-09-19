from pyamaze import maze, agent
from collections import deque

def dfs(m):
    start = (m.rows, m.cols)
    stack = deque([start])
    visited = {start: None}
    traversal_order = []

    while stack:
        cell = stack.pop()
        traversal_order.append(cell)

        for direction in 'ESNW':  # DFS direction preference
            if m.maze_map[cell][direction]:
                if direction == 'E':
                    nextCell = (cell[0], cell[1] + 1)
                elif direction == 'W':
                    nextCell = (cell[0], cell[1] - 1)
                elif direction == 'N':
                    nextCell = (cell[0] - 1, cell[1])
                elif direction == 'S':
                    nextCell = (cell[0] + 1, cell[1])

                if nextCell not in visited:
                    stack.append(nextCell)
                    visited[nextCell] = cell

    # reconstruct path
    path = {}
    if (1, 1) in visited:
        cell = (1, 1)
        while cell != start:
            path[visited[cell]] = cell
            cell = visited[cell]

    return path, traversal_order


if __name__ == "__main__":
    size = int(input("Enter the size of maze: "))
    m = maze(size, size)
    m.CreateMaze()

    path, traversal = dfs(m)
    print("DFS Traversal Order:", traversal)

    # Agent showing final path
    a = agent(m, x=m.rows, y=m.cols, footprints=True, filled=True,
              color='red', shape='arrow')
    m.tracePath({a: path}, delay=100)

    # Agent showing traversal order
    b = agent(m, x=m.rows, y=m.cols, footprints=True, color='blue')
    traversal_path = {traversal[i]: traversal[i+1] for i in range(len(traversal)-1)}
    m.tracePath({b: traversal_path}, delay=50)

    m.run()
