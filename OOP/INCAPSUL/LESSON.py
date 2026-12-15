# class Computer:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def display_info(self):
#         return f"{self.brand} {self.model}"
#
#
# class CPU(Computer):
#     def __init__(self, brand, model, cores):
#         super().__init__(brand, model)
#         self.cores = cores
#
#     def display_info(self):
#         return f"CPU: {super().display_info()}, ядер: {self.cores}"
#
#
# class GPU(Computer):
#     def __init__(self, brand, model, vram):
#         super().__init__(brand, model)
#         self.vram = vram
#
#     def display_info(self):
#         return f"GPU: {super().display_info()}, видеопамять: {self.vram} ГБ"
#
#
#
# computer = Computer("Dell", "XPS")
# cpu = CPU("Intel", "Core i9", 16)
# gpu = GPU("NVIDIA", "RTX 4090", 24)
#
# print(computer.display_info())
# print(cpu.display_info())
# print(gpu.display_info())
#


# class Computer:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#         self.powered_on = False
#
#     def power_on(self):
#         self.powered_on = True
#         print(f"{self.brand} {self.model} включён")
#
#     def power_off(self):
#         self.powered_on = False
#         print(f"{self.brand} {self.model} выключен")
#
#     def display_status(self):
#         status = "включен" if self.powered_on else "выключен"
#         print(f"{self.brand} {self.model}: {status}")
#
#
# class Laptop(Computer):
#     def __init__(self, brand, model, battery_life):
#         super().__init__(brand, model)
#         self.battery_life = battery_life  # в часах
#
#     def power_on(self):
#         if self.battery_life <= 0:
#             print(f"{self.brand} {self.model}: аккумулятор разряжен, включить нельзя")
#             return
#         super().power_on()
#
#     def display_status(self):
#         super().display_status()
#         print(f"Автономная работа: {self.battery_life} ч")
#
#
#
# pc = Computer("Dell", "XPS")
# pc.display_status()
# pc.power_on()
# pc.display_status()
#
# laptop = Laptop("Lenovo", "ThinkPad", 10)
# laptop.power_on()
# laptop.display_status()
# laptop.power_off()