import os
import colorama
from colorama import Fore, Back, Style

colorama.init(autoreset=True)

class Location:
    def __init__(self, name, coords, color, points):
        self.name = name
        self.coords = set(coords)
        self.color = color
        self.points = points

locations = [

    Location("Gate(Entrance)", [(x, y) for x in range(18, 19) for y in range(6, 8)], Back.GREEN, [{6, 19}, {7, 19}]),
    Location("Canteen", [(x, y) for x in range(15, 19) for y in range(0, 6)], Back.WHITE, [{5, 15}]),
    Location("Parking Lot", [(x,y) for x in range(6, 13) for y in range(0, 6)], Back.CYAN, [{4, 6}, {4, 12}]),
    Location("Bakanting Lote 1", [(x,y) for x in range(17, 19) for y in range(8, 15)], Back.MAGENTA, [{8, 17}, {14, 17}]),
    Location("Bakanting Lote 2", [(x,y) for x in range(7, 16) for y in range(8, 15)], Back.MAGENTA, [{8, 7}, {14, 7}]),
    Location("Registrar", [(x,y) for x in range(0, 3) for y in range(1, 4)], Back.BLUE, [{1, 0}, {2, 0}]),
    Location("AC Building", [(x,y) for x in range(15, 19) for y in range(17, 21)], Back.LIGHTRED_EX, [{17, 17}]),
    Location("SC Building", [(x,y) for x in range(0, 4) for y in range(4, 8)], Back.LIGHTRED_EX, [{4, 0}, {7, 0}]),
    Location("College Building", [(x,y) for x in range(0, 4) for y in range(8, 17)], Back.LIGHTGREEN_EX, [{8, 3}, {12, 3},{16, 3}]),
    Location("Flag Pole", [(x,y) for x in range(5,6) for y in range(10, 15)], Back.LIGHTYELLOW_EX, [{10, 5}, {14, 5}]),
    Location("GYM", [(x,y) for x in range(0, 6) for y in range(17, 21)], Back.LIGHTCYAN_EX, [{17, 4}]),
    Location("SHS Building2", [(x,y) for x in range(7, 15) for y in range(17, 21)], Back.LIGHTMAGENTA_EX, [{17, 7}, {20, 7}]),
    Location("Gate(Exit)", [(x,y) for x in range(18, 19) for y in range(15, 17)], Back.GREEN, [{15, 18}, {16, 18}]),
]


location_map = {}
for loc in locations:
    for coord in loc.coords:
        location_map[coord] = loc

def draw_grid(rows=20, cols=21):
    print("\nMap View (20x20):")
    for r in range(rows):
        for c in range(cols):
            if (r, c) in location_map:
                print(f"{location_map[(r, c)].color}  ", end="")
            else:
                print("· ", end="")
        print()

# CLI menu
def cli():
    os.system('clear' if os.name != 'nt' else 'cls')
    print("🗺️ College of Mary Immaculate Grid Map\n")
    draw_grid()
    print("\nCMI MAP:")
    for loc in locations:
        print(f"{loc.color}  {Style.RESET_ALL} {loc.name}")

if __name__ == "__main__":
    cli()
