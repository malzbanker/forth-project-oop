# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, percent):
        print(f"{self.brand} {self.model} is charging: +{percent}%")

    def __str__(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}mAh"

# Child class (inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮 with {self.cooling_system} cooling.")

    def __str__(self):
        return super().__str__() + f" | Cooling: {self.cooling_system}"
    

# Testing objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 5000)
phone2 = GamingPhone("Asus", "ROG Phone 6", 512, 6000, "Liquid Cooling")

print(phone1)
phone1.call("0912345678")
phone1.charge(20)

print("\n" + str(phone2))
phone2.play_game("PUBG Mobile")
