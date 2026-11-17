class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days
        self.growth_rate = 0.8

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")   

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate ,1)

    def age(self) -> None:
        self.days = +1

def main() -> None:
    print("=== Plant Factory Output ===")

    rose = Plant("Rose", 25.0, 30)
    oak = Plant("oak", 100, 365)
    cactus= Plant("cactus", 100, 365)
    Sunflower = Plant("Sunflower", 100, 365)
    Fern = Plant("Fern", 100, 365)

    print("Created: ", end="")

    rose.show()
    oak.show()
    cactus.show()
    Sunflower.show()
    Fern.show()


if __name__ == "__main__":
    main()