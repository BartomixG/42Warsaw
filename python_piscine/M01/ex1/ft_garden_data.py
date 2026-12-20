class Plant:
    registry = []

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
        Plant.registry.append(self)

    def __str__(self):
        return (self.name.capitalize() + ": " + str(self.height) + "cm, "
                + str(self.age) + " days old")

    def show():
        print("=== Welcome to My Garden ===")
        for element in Plant.registry:
            print(element)


def main():
    Plant("rose", 25, 30)
    Plant("sunflower", 80, 45)
    Plant("cacuts", 15, 120)()
    Plant.show()


if __name__ == "__main__":
    main()
