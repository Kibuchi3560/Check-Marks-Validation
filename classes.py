class MobilePhone:
    def __init__(self, brand, model, storage_capacity):
        self.brand = brand
        self.model = model
        self.storage_capacity = storage_capacity

    def display_info(self):
        return(f"Brand: {self.brand}, Model: {self.model}, Storage Capacity: {self.storage_capacity}GB")

    def make_call(self, name):
        return(f"The phone is calling {name}...")


Motorolla = MobilePhone("Motorolla", "G22", 128)
print(Motorolla.display_info())
print(Motorolla.make_call("John"))

def fatorialize(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        return (n * fatorialize(n - 1))

i1 = fatorialize(5)
print(i1)

Tv_brands = {
    "Sony": "Bravia X900H",
    "Samsung": "QLED Q900",
    "LG": "Cinematic OLED",
    "Hisense": "H9G Quantum",
}

Tv_brands["TCL"] = "6-Series Roku TV"
print(Tv_brands.keys())