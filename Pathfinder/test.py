import colorama
from colorama import Fore, Back, Style

class GridMap:
    def __init__(self, rows=25, cols=25):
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
    
    def show(self):
        print("\n   " + " ".join(f"{c:2}" for c in range(self.cols)))
        for r in range(self.rows):
            print(f"{r:2} " + " ".join(self.grid[r]))
        print()

    def fill_area(self, x_range, y_range, symbol="■"):
        """Fill an area with a symbol."""
        for x in x_range:
            for y in y_range:
                self._set_cell(x, y, symbol)


# Example usage
grid = GridMap()

# College Building rooms
grid.fill_area(range(1), range(8, 17), '🟦')
grid.fill_area(range(7), range(7, 8), '🟦')
grid.fill_area(range(7), range(17, 18), '🟦')

grid.add_room("Clinic", [(5, 8)], symbol='🟧')
for idx, col in enumerate(range(9, 12), start=101):
    grid.add_room(f"CB{idx}", [(5, col)], symbol='🟨')

grid.add_room("Admin Office", [(5, 16)], symbol='🟧')
for idx, col in enumerate(range(13, 16), start=105):
    grid.add_room(f"CB{idx}", [(5, col)], symbol='🟨')

for idx, col in enumerate(range(8, 12), start=201):
    grid.add_room(f"CB{idx}", [(3, col)], symbol='🟨')

for idx, col in enumerate(range(13, 17), start=205):
    grid.add_room(f"CB{idx}", [(3, col)], symbol='🟨')


grid.add_room(f"Reception", [(1, 8)], symbol='🟧')
grid.add_room(f"Library", [(1, 9)], symbol='🟨')
grid.add_room(f"Library", [(1, 10)], symbol='🟨')

for i in range(13, 17):
    grid.add_room(f"Auditorium", [(1, i)], symbol='🟨')

# Area for SC Building
grid.fill_area(range(4), range(3, 7), '🟪')
grid.add_block(4, 3, '🟪')
grid.add_block(4, 6, '🟪')
for i in range(4, 6):
    grid.add_room(f"SC", [(4, i)], symbol='🟪')

# Registrar
grid.fill_area(range(0, 3), range(0, 3), '⬜')
grid.add_block(2, 0, '⬜')
grid.add_block(2, 2, '⬜')
for i in range(0, 3):
    grid.add_room(f"Registrar", [(2, i)], symbol='⬜')


# Parking Lot
grid.fill_area(range(10, 21), range(0, 6), '🟧')
grid.add_block(20, 5, '🟧')
for i in range(0, 6):
    grid.add_room("Parking Lot", [(20, i)], symbol='🟧')
    
# GYM
grid.fill_area(range(0, 10), range(18, 23), '🟥')
grid.add_block(0, 18, '🟥')
grid.add_block(9, 22, '🟥')
for i in range(18, 23):
    grid.add_room("GYM", [(3, i)], symbol='🟥')

# Canteen
grid.fill_area(range(23, 25), range(0, 6), '⬜')
grid.add_block(24, 5, '⬜')
for i in range(0, 6):
    grid.add_room("Canteen", [(24, i)], symbol='⬜')



grid.show()
print("Coordinates of CB204:", grid.get_room_coords("Auditorium"))
print("Coordinates of CB204:", grid.get_room_coords("CB101"))
print("Coordinates of CB204:", grid.get_room_coords("CB102"))
print("Coordinates of CB204:", grid.get_room_coords("CB103"))
print("Coordinates of CB204:", grid.get_room_coords("Clinic"))
