# smartphone.py

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # encapsulated attribute (private)

    def call(self, number):
        print(f"Calling {number} from {self.model}...")

    def get_storage(self):
        return f"{self.__storage}GB storage"

# Inheritance
class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, strap_color):
        super().__init__(brand, model, storage)
        self.strap_color = strap_color

    def call(self, number):  # Polymorphism (overriding)
        print(f"Making a quick wrist call to {number} using {self.model} smartwatch!")

# Example usage
phone = Smartphone("Samsung", "Galaxy S23", 256)
print(phone.get_storage())
phone.call("0757380289")

watch = Smartwatch("Apple", "Watch Series 9", 64, "Black")
watch.call("0712345678")
