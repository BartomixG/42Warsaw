class Plant:
    registry = []

    def __init__(self, name: str, height: float, age: int,
                 growth: float) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age
        self.growth = growth
        Plant.registry.append(self)
        print(f"Created: {self}")

    def __str__(self) -> str:
        return (self.name + ": " + str(self.height) + "cm, "
                + str(self.age) + " days old")

    def show():
        print("=== Welcome to My Garden ===")
        for element in Plant.registry:
            print(element)

    def age(self, value) -> None:
        if (value < 0):
            print(self.name + "Error, , age can't be negative")
            print("Age update rejected")
            return
        self.age = value

    def height(self, value) -> None:
        if (value < 0):
            print(self.name + "Error, , height can't be negative")
            print("Age update rejected")
            return
        self.age = value

    def name(self, value) -> None:
        self.name = value

    def growth(self, value) -> None:
        self.growth = value

    def grow(self) -> None:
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


def main() -> None:
    rose = Plant("rose", 25.0, 30, 0.4)
    Plant("sunflower", 80.0, 45, 0.2)
    Plant("cacuts", 15.0, 120, 0.04)
    Plant("oak", 200.0, 365, 0.5)
    Plant("fern", 15.0, 120, 0.3)

    print("=== SHOW TEST ===")
    Plant.show()

    rose.age = -1
    rose.heght = -2


if __name__ == "__main__":
    main()
