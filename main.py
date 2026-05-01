class Device:
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def turn_on(self):
        print("Qurilma yoqildi")


class Smartphone(Device):
    def __init__(self, name, brand, os, camera):
        super().__init__(name, brand)
        self.os = os
        self.camera = camera

    def turn_on(self):
        super().turn_on()
        print(f"{self.name} ishga tushdi")

    def specs(self):
        print(f"OS: {self.os}")
        print(f"Kamera: {self.camera}")


s1 = Smartphone("iPhone", "Apple", "iOS", "12MP")

s1.turn_on()
s1.specs()
