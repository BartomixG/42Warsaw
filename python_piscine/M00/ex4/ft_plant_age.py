def ft_plant_age():
    val = int(input("Enter plant age in days: "))
    if (val > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
