class Grandfather:
    def house(self):
        print("Grandfahther owns the house")

class father(Grandfather):
    def car(self):
        print("father owns the car")
        
class son(father):
    def bike(self):
        print("son owns the bike")


sn = son()
sn.house()
sn.car()
sn.bike()