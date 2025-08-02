class Node:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent

class DFSPathfinder:
    def __init__(self, size=10):
        self.size = size
        self.grid = [['⬜' for _ in range(size)] for _ in range(size)]
        self.start = None
        self.goal = None
        self.visited = [[False for _ in range(size)] for _ in range(size)]
        self.found = False
        self.goal_node = None

    def set_start(self, x, y):
        self.start = Node(x, y)
        self.grid[y][x] = '🟩'

    def set_goal(self, x, y):
        self.goal = Node(x, y)
        self.grid[y][x] = '🟥'

    def set_block(self, x, y):
        if self.grid[y][x] not in ['🟩', '🟥']:
            self.grid[y][x] = '⬛'

    def is_valid(self, x, y):
        return (
            0 <= x < self.size and
            0 <= y < self.size and
            self.grid[y][x] in ['⬜', '🟥'] and
            not self.visited[y][x]
        )

    def find_path(self):
        if not self.start or not self.goal:
            raise ValueError("Start or goal not set.")

        self.dfs(self.start)
        if self.found:
            self.path(self.goal_node)
            return True
        return False

    def dfs(self, node):
        if self.found:
            return

        self.visited[node.y][node.x] = True

        if node.x == self.goal.x and node.y == self.goal.y:
            self.goal_node = node
            self.found = True
            return

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for dx, dy in directions:
            nx, ny = node.x + dx, node.y + dy
            if self.is_valid(nx, ny):
                self.dfs(Node(nx, ny, node))

    def path(self, node):
        while node:
            if self.grid[node.y][node.x] not in ['🟩', '🟥']:
                self.grid[node.y][node.x] = '🟨'
            node = node.parent

    def display(self):
        for row in self.grid:
            print(' '.join(row))
        print()

if __name__ == "__main__":
    pathfind = DFSPathfinder(size=10)
    pathfind.set_start(0,0)
    pathfind.set_goal(9,8)

    blocks = [
        (0, 1), (1, 1), (2, 1), (4, 1), (5, 1),(6, 1), (7, 1), (8, 1), (9, 1),
        (8, 9),(7,8)
    ]
    for x, y in blocks:
        pathfind.set_block(x, y)

    if pathfind.find_path():
        print("Path found.")
    else:
        print("No path found.")

    pathfind.display()