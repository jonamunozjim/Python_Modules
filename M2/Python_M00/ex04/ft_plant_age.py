def ft_plant_age() -> None:
    age = int(input("Enter plant age in days: "))
    if age > 6:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
