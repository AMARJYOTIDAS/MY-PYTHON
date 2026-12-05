
# single inheritance
# =========
# class father:
#     def house(self):
#         print("fahther owns the house")

# class son(father):
#     def bike(self):
#         print("son owns the bike")

# fth = father()
# fth.house()
# sn = son()
# sn.house()
# sn.bike()

# -----------------------
# multiple inheritance
class father:
    def house(self):
        print("fahther owns the house")

class mother:
    motherWeight = 40
    def cook(self):
        print("mother cooks meal")
        print("everybody eats meal")

class son(father,mother):
    def bike(self):
        print("son owns the bike")


fth = father()
fth.house()
sn = son()
sn.house()
sn.bike()
sn.cook()
print(sn.motherWeight)