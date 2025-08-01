import os
from collections import deque
from time import sleep

class Location:
    def __init__(self, name, coords, emoji):
        self.name = name
        self.coords = set(coords)
        self.emoji = emoji

def get_accessible_edges(coords, grid_map):
    """Find coordinates adjacent to walkable paths (not inside blocks)"""
    edges = set()
    for (r, c) in coords:
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (0 <= nr < len(grid_map) and 
                0 <= nc < len(grid_map[0]) and
                grid_map[nr][nc] == "· "):
                edges.add((nr, nc))
    return edges

locations = [
    Location("Gate(Entrance)", [(18, 6), (18, 7)], "🟩"),
    Location("Canteen", [(x, y) for x in range(15, 19) for y in range(0, 6)], "⬜️"),
    Location("Parking Lot", [(x, y) for x in range(6, 13) for y in range(0, 6)], "🟦"), 
    Location("Bakanting Lote 1", [(x, y) for x in range(17, 19) for y in range(8, 15)], "🟪"),
    Location("Bakanting Lote 2", [(x, y) for x in range(7, 16) for y in range(8, 15)], "🟪"),
    Location("Registrar", [(x, y) for x in range(0, 3) for y in range(1, 4)], "🟦"),
    Location("AC Building", [(x, y) for x in range(15, 19) for y in range(17, 21)], "🟥"),
    Location("SC Building", [(x, y) for x in range(0, 4) for y in range(4, 8)], "🟥"),
    Location("College Building", [(x, y) for x in range(0, 4) for y in range(8, 17)], "🟩"),
    Location("Flag Pole", [(5, y) for y in range(10, 15)], "🟨"),
    Location("GYM", [(x, y) for x in range(0, 6) for y in range(17, 21)], "🟦"),
    Location("SHS Building2", [(x, y) for x in range(7, 15) for y in range(17, 21)], "🟪"),
    Location("Gate(Exit)", [(18, 15), (18, 16)], "🟩"),
]

grid_map = [["· " for _ in range(21)] for _ in range(20)]

for loc in locations:
    for r, c in loc.coords:
        if 0 <= r < len(grid_map) and 0 <= c < len(grid_map[0]):
            grid_map[r][c] = loc.emoji

location_edges = {}
for loc in locations:
    location_edges[loc.name] = get_accessible_edges(loc.coords, grid_map)

def draw_map(grid_map, path=None, current=None, start=None, end=None):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nBFS Pathfinding Visualization:\n")
    print("Legend:")
    print("🟢 Start             🔴 End")
    print("🔵 Current           ⚪️ Path")
    print("· Walkable           Blocks: 🟩⬜️🟦🟪🟥🟨")
    print("\nCurrent Map:")
    
    for r in range(len(grid_map)):
        for c in range(len(grid_map[r])):
            coord = (r, c)
            if start and coord == start:
                print("🟢", end="")
            elif end and coord == end:
                print("🔴", end="")
            elif current and coord == current:
                print("🔵", end="")
            elif path and coord in path:
                print("⚪️", end="") 
            else:
                print(grid_map[r][c], end="")
        print()

def bfs(grid_map, start, end, visualize=False):
    if start == end:
        return [start]
    
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        (r, c), path = queue.popleft()
        
        if visualize:
            draw_map(grid_map, path, (r, c), start, end)
            print(f"\nCurrent: ({r},{c}) | Queue: {len(queue)} | Visited: {len(visited)}")
            sleep(0.2)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc

            if (0 <= nr < len(grid_map) and 
                0 <= nc < len(grid_map[0]) and
                (nr, nc) not in visited):

                if (nr, nc) == end:
                    final_path = path + [(nr, nc)]
                    if visualize:
                        draw_map(grid_map, final_path, None, start, end)
                    return final_path

                if grid_map[nr][nc] == "· ":
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + [(nr, nc)]))
    
    return None

def cli():
    print("Available Locations:")
    for i, loc in enumerate(locations):
        edges = location_edges[loc.name]
        if edges:
            print(f"{i+1}. {loc.emoji} {loc.name} (Access points: {len(edges)})")
        else:
            print(f"{i+1}. {loc.emoji} {loc.name} (No access points!)")
    
    try:
        start_idx = int(input("\nStart location #: ")) - 1
        end_idx = int(input("End location #: ")) - 1
        
        if not (0 <= start_idx < len(locations)) or not (0 <= end_idx < len(locations)):
            print("Invalid location selection!")
            return
        
        start_loc = locations[start_idx]
        end_loc = locations[end_idx]
        
        start_edges = sorted(location_edges[start_loc.name])
        if not start_edges:
            print(f"\n❌ {start_loc.name} has no accessible edge points!")
            return
            
        print(f"\nStart points for {start_loc.name}:")
        for i, p in enumerate(start_edges):
            print(f"{i+1}. {p}")
        
        start_choice = int(input("Select start point: ")) - 1
        if not (0 <= start_choice < len(start_edges)):
            print("Invalid start point selection!")
            return
        start = start_edges[start_choice]
        
        end_edges = sorted(location_edges[end_loc.name])
        if not end_edges:
            print(f"\n❌ {end_loc.name} has no accessible edge points!")
            return
            
        print(f"\nEnd points for {end_loc.name}:")
        for i, p in enumerate(end_edges):
            print(f"{i+1}. {p}")
        
        end_choice = int(input("Select end point: ")) - 1
        if not (0 <= end_choice < len(end_edges)):
            print("Invalid end point selection!")
            return
        end = end_edges[end_choice]
        
        print(f"\nFinding path from {start} to {end}...")
        visualize = input("Visualize? (y/n): ").lower().startswith('y')
        
        path = bfs(grid_map, start, end, visualize=visualize)
        
        if path:
            if not visualize:
                draw_map(grid_map, path, None, start, end)
            print(f"\n✅ Found path with {len(path)} steps!")
            print(f"Distance: {len(path) - 1} moves")
            if len(path) <= 20:
                print(f"Path: {path}")
        else:
            print("\n❌ No valid path exists!")
            
    except (ValueError, IndexError):
        print("Invalid input! Please enter valid numbers.")
    except KeyboardInterrupt:
        print("\nPathfinding interrupted!")

if __name__ == "__main__":
    try:
        cli()
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")