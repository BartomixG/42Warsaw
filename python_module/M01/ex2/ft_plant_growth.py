class Plant:
    registry = []

    def __init__(self, name, height, age, growth):
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth
        Plant.registry.append(self)

    def __str__(self):
        return (self.name.capitalize() + ": " + str(self.height) + "cm, "
                + str(self.age) + " days old")

    def show():
        print("=== Welcome to My Garden ===")
        for element in Plant.registry:
            print(element)

    def age(self, value):
        self.age = value

    def height(self, value):
        self.age = value

    def grow(self):
        print("=== Garden Plant Growth ===")
        print(self)

        for i in range(7):
            print(f"=== Day {i} ===")
            for element in Plant.registry:
                element.age += 1
                element.height += self.growth
                element.height = round(element.height, 2)
            print(self)

        print("Growth this week: " + str(round(7 * self.growth, 2)) + "cm")


def main():
    rose = Plant("rose", 25, 30, 0.4)
    Plant("sunflower", 80, 45, 0.2)
    Plant("cacuts", 15, 120, 0.04)
    Plant.show()
    print("\n\n")
    rose.grow()
    print("\n\n")
    Plant.show()


if __name__ == "__main__":
    main()
