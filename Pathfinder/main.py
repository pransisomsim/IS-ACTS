locations = ["Gate(entance)",
             "Canteen",
             "Parking Lot",
             "Bakanting Lote",
             "Registrar",
             "AC Building",
             "College Building",
             "Flag Pole",
             "GYM",
             "SHS Building2",
             "Gate(Exit)"]

neighbors = {"Gate(Entrance)":["Canteen","Bakanteng Lote"],
              "Canteen":["Parking Lot","Gate(Entrance)"],
              "Parking Lot":["AC Building","canteen"],
              "Bakanting Lote":["Flag Pole","SHS Building1","Gate(Exit)","Gate(Entrance)"],
              "Registrar":["AC Building"],
              "AC Building":["Registrar","College Building","Parking Lot"],
              "College Building":["AC Building","Flag Pole"],
              "SHS Building1":["Gate(Exit)","Bakanting Lote"],
              "SHS BUilding2":["GYM","SHS Building1"],
              "Gate(Exit)": ["Bakanting Lote"]}

def location_display():
    print(f"School Location Avalable:")
    for i,loc in enumerate(locations,1):
        print(f"{i}.{loc}")

print("-------------------------------")
print("College Of Mary Immaculate MAP")
print("-------------------------------")

while True:
    location_display()
    start = input("Enter Starting Location(name): ")
    goal = input("Enter Destination Location(name): ")

    if start not in locations or goal not in locations:
        print("Invalid location. Please enter the correct location.")

    print(f"\nYou are now pathing from {start} to {goal}.")

    another = input("Do you want to find another path? (y/n): ")
    if another.lower == "n":
        break

print("Thank you for using College of Mary Immaculate Map!")