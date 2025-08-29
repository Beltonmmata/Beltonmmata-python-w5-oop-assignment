# ==========================
# Activity 1: Design Your Own Class
# ==========================

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB")


# Inheritance example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game):
        print(f"{self.brand} {self.model} with {self.gpu} GPU is playing {game} 🎮")


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "S24", 256)
    phone1.info()
    phone1.call("0712345678")

    gphone = GamingPhone("Asus", "ROG 7", 512, "Adreno 730")
    gphone.info()
    gphone.play_game("Call of Duty Mobile")
