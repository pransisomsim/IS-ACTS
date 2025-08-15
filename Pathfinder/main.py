from collections import deque

class GridMap:
    def __init__(self, rows=27, cols=27):
        self.rows = rows
        self.cols = cols
        self.grid = [["⬛" for _ in range(cols)] for _ in range(rows)]
        self.rooms = {}
    
    def _in_bounds(self, x, y):
        return 0 <= x < self.rows and 0 <= y < self.cols

    def _set_cell(self, x, y, symbol):
        if self._in_bounds(x, y):
            self.grid[x][y] = symbol
        else:
            print(f"Out of bounds: ({x},{y})")

    def add_block(self, x, y, symbol="■"):
        self._set_cell(x, y, symbol)
    
    def remove_block(self, x, y):
        self._set_cell(x, y, "⬛")
    
    def add_room(self, name, coords, symbol="■"):
        name = name.lower()
        valid_coords = {(x, y) for x, y in coords if self._in_bounds(x, y)}
        for x, y in valid_coords:
            self.grid[x][y] = symbol

        if name in self.rooms:
            self.rooms[name].update(valid_coords)
        else:
            self.rooms[name] = valid_coords

    def remove_room(self, name):
        if name not in self.rooms:
            print(f"No such room: {name}")
            return
        for x, y in self.rooms[name]:
            self.grid[x][y] = "⬛"
        del self.rooms[name]
    
    def get_room_coords(self, name):
        return self.rooms.get(name, set())
    
    def is_walkable(self, x, y):
        if not self._in_bounds(x, y):
            return False
        return self.grid[x][y] == "⬛"
    
    def get_neighbors(self, x, y):
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # right, left, down, up
        neighbors = []
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_walkable(nx, ny):
                neighbors.append((nx, ny))
        
        return neighbors
    
    def bfs_pathfind(self, start, goal):
        start_pos = self._resolve_position(start)
        goal_pos = self._resolve_position(goal)
        
        if not start_pos or not goal_pos:
            return None
        
        if start_pos == goal_pos:
            return [start_pos]
        
        queue = deque([(start_pos, [start_pos])])
        visited = {start_pos}
        
        while queue:
            (x, y), path = queue.popleft()
            
            for nx, ny in self.get_neighbors(x, y):
                if (nx, ny) == goal_pos:
                    return path + [(nx, ny)]
                
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))
        
        return None  # No path found
    
    def _resolve_position(self, pos):
        if isinstance(pos, str):
            entrance = self.get_room_entrance(pos)
            if not entrance:
                print(f"No walkable entrance found for room '{pos}'")
                return None
            return entrance
        elif isinstance(pos, tuple) and len(pos) == 2:
            x, y = pos
            if self._in_bounds(x, y):
                if not self.is_walkable(x, y):
                    print(f"Position {pos} is not walkable")
                    return None
                return pos
            else:
                print(f"Position {pos} is out of bounds")
                return None
        else:
            print(f"Invalid position format: {pos}")
            return None
    
    def find_nearest_walkable(self, x, y, max_distance=5):
        if self.is_walkable(x, y):
            return (x, y)
        
        queue = deque([(x, y, 0)])
        visited = {(x, y)}
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        while queue:
            cx, cy, dist = queue.popleft()
            
            if dist > max_distance:
                continue
            
            for dx, dy in directions:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in visited and self._in_bounds(nx, ny):
                    visited.add((nx, ny))
                    if self.is_walkable(nx, ny):
                        return (nx, ny)
                    queue.append((nx, ny, dist + 1))
        
        return None
    
    def get_room_entrance(self, room_name):
        room_coords = self.get_room_coords(room_name)
        if not room_coords:
            return None
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for rx, ry in room_coords:
            for dx, dy in directions:
                nx, ny = rx + dx, ry + dy
                if self.is_walkable(nx, ny):
                    return (nx, ny)
        
        return None
    
    def show_path(self, path, path_symbol="🟩"):
        if not path:
            print("No path to display")
            return
        
        display_grid = [row[:] for row in self.grid]
        
        print(f"Showing path with {len(path)} steps:")
        print("Path coordinates:", [f"({x},{y})" for x, y in path])
        
        for i, (x, y) in enumerate(path):
            if i == 0:
                display_grid[x][y] = "🟢"
            elif i == len(path) - 1:
                display_grid[x][y] = "🔴"
            else:
                display_grid[x][y] = path_symbol
        
        # Display
        print("\n   " + " ".join(f"{c:2}" for c in range(self.cols)))
        for r in range(self.rows):
            print(f"{r:2} " + " ".join(display_grid[r]))
        print(f"\nPath length: {len(path)} steps")
        print("🟢 = Start, 🔴 = End, 🟩 = Path")
        print()
    
    def show(self):
        print("\n   " + " ".join(f"{c:2}" for c in range(self.cols)))
        for r in range(self.rows):
            print(f"{r:2} " + " ".join(self.grid[r]))
        print()

    def fill_area(self, x_range, y_range, symbol="■"):
        for x in x_range:
            for y in y_range:
                self._set_cell(x, y, symbol)


grid = GridMap()

grid.fill_area(range(1), range(8, 19), '🟦')
grid.fill_area(range(10), range(7, 8), '🟦')
grid.fill_area(range(10), range(19, 20), '🟦')
grid.fill_area(range(9,10), range(9, 13), '🟦')
grid.fill_area(range(9,10), range(14, 18), '🟦')

grid.fill_area(range(3, 4), range(8, 12), '🟦')
grid.fill_area(range(3, 4), range(15, 19), '🟦')

grid.fill_area(range(6, 7), range(8, 12), '🟦')
grid.fill_area(range(6, 7), range(15, 19), '🟦')

grid.fill_area(range(3, 5), range(12, 13), '🟦')
grid.fill_area(range(3, 5), range(14, 15), '🟦')

grid.fill_area(range(6, 8), range(12, 13), '🟦')
grid.fill_area(range(6, 8), range(14, 15), '🟦')

grid.add_room("Clinic", [(7, 8)], symbol='🟧')
for idx, col in enumerate(range(9, 12), start=101):
    grid.add_room(f"CB{idx}", [(7, col)], symbol='🟨')

grid.add_room("Admin", [(7, 18)], symbol='🟧')

for idx, col in enumerate(range(15, 18), start=105):
    grid.add_room(f"CB{idx}", [(7, col)], symbol='🟨')

for idx, col in enumerate(range(8, 12), start=201):
    grid.add_room(f"CB{idx}", [(4, col)], symbol='🟨')

for idx, col in enumerate(range(15, 19), start=205):
    grid.add_room(f"CB{idx}", [(4, col)], symbol='🟨')

grid.add_room(f"Reception", [(1, 8)], symbol='🟧')
grid.add_room(f"Library", [(1, 9)], symbol='🟨')
grid.add_room(f"Library", [(1, 10)], symbol='🟨')
grid.add_room(f"Room", [(1, 11)], symbol='🟨')
grid.add_block(1, 12, '🟦')
grid.add_block(1, 13, '🟦')
grid.add_block(1, 14, '🟦')

for i in range(15, 19):
    grid.add_room(f"Auditorium", [(1, i)], symbol='🟨')

#Flag Pole
grid.fill_area(range(11, 13), range(10, 15), '🟪')

# SC Building
grid.fill_area(range(9), range(3, 7), '🟪')
grid.add_block(9, 3, '🟪')
grid.add_block(9, 6, '🟪')
for i in range(4, 6):
    grid.add_room(f"SC", [(9, i)], symbol='🟨')

# Registrar
grid.fill_area(range(0, 5), range(0, 3), '⬜')
grid.add_block(5, 0, '⬜')
grid.add_block(5, 1, '⬜')
grid.add_room(f"Registrar", [(5, 2)], symbol='🟨')


# Parking Lot
grid.fill_area(range(13, 21), range(0, 5), '🟧')
for i in range(0, 5):
    grid.add_room("Parking", [(12, i)], symbol='🟧')
    grid.add_room("Parking", [(20, i)], symbol='🟧')
    
# GYM
grid.fill_area(range(0, 10), range(20, 27), '🟥')

for i in range(20, 27):
    grid.add_room("GYM", [(10, i)], symbol='🟥')

# Construction Site
grid.fill_area(range(14, 27), range(8, 17), '🟫')

# Canteen
grid.fill_area(range(23, 27), range(0, 6), '⬜')
grid.add_room("Canteen", [(23, 4)], symbol='⬜')

# Entrance Gate
grid.add_room("Entrance", [(26, 6)], symbol='🟩')
grid.add_room("Entrance", [(26, 7)], symbol='🟩')

# Exit Gate
grid.add_room("Exit", [(26, 17)], symbol='🟩')
grid.add_room("Exit", [(26, 18)], symbol='🟩')
grid.add_room("Exit", [(26, 19)], symbol='🟩')

# SHS Building
grid.fill_area(range(12, 13), range(19, 25), '🟪')
grid.fill_area(range(13, 21), range(22, 23), '🟪')
grid.fill_area(range(20, 21), range(21, 27), '🟪')
grid.add_room("SHS101", [(13, 19)], symbol='🟨')
grid.add_room("SHS102", [(15, 19)], symbol='🟨')
grid.add_room("Guidance", [(17, 19)], symbol='🟨')

grid.add_room("SHS203", [(13, 20)], symbol='🟨')
grid.add_room("SHS202", [(15, 20)], symbol='🟨')
grid.add_room("SHS201", [(17, 20)], symbol='🟨')

for x in range(14, 22 , 2):
    grid.add_block(x, 20, '🟪')
    
for x in range(14, 22 , 2):
    grid.add_block(x, 19, '🟪')


grid.add_room("SHS208", [(14, 24)], symbol='🟨')
grid.add_room("SHS209", [(16, 24)], symbol='🟨')
grid.add_room("SHS210", [(18, 24)], symbol='🟨')

grid.add_room("SHS105", [(14, 25)], symbol='🟨')
grid.add_room("SHS106", [(16, 25)], symbol='🟨')
grid.add_room("SHS107", [(18, 25)], symbol='🟨')

for x in range(15, 21 , 2):
    grid.add_block(x, 25, '🟪')

for x in range(15, 21 , 2):
    grid.add_block(x, 24, '🟪')
    
#AC Building
grid.add_room("AC", [(23, 20)], symbol='🟨')
grid.fill_area(range(21, 27), range(21, 27), '⬜')
grid.fill_area(range(21, 23), range(20, 21), '⬜')
grid.fill_area(range(24, 27), range(20, 21), '⬜')

print("Original Grid:")
grid.show()

def main_cli():
    print("Campus Pathfinder CLI")
    print("Commands:")
    print("  show                - Display the current grid")
    print("  path start end      - Find path between rooms")
    print("  exit                - Quit the program")
    print()

    while True:
        cmd = input("> ").strip()
        if not cmd:
            continue

        parts = cmd.split()
        action = parts[0].lower()

        if action == "exit":
            print("Goodbye!")
            break

        elif action == "show":
            grid.show()

        elif action == "path" and len(parts) == 3 or len(parts) == 4:
            start, end = parts[1], parts[2]
            path = grid.bfs_pathfind(start.lower(), end.lower())
            if path:
                grid.show_path(path)
            else:
                print(f"No path found from {start} to {end}")

        else:
            print("Unknown command or wrong arguments.")

if __name__ == "__main__":
    main_cli()
