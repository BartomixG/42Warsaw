def recursion_print(stop, days):


    if (days <= stop):
        print("Day:", days)
        days += 1
        recursion_print(stop, days)
    else:
        print("Harvest time!")

def ft_count_harvest_recursive():

    stop = int(input("Days until harvest: "))
    recursion_print(stop, 1)
