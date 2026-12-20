def ft_water_reminder():
    val = int(input("Days since last watering: "))
    if (val > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")
