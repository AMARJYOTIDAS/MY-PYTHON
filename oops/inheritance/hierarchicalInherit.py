
class Animal:
    def domestic(self):
        print(" all are doemstic animal")

class cat(Animal):
    def meown(self):
        print("meown")
        
class hen(Animal):
    def kuku(self):
        print("kukuku")

c = cat()
h = hen()
c.domestic()
c.meown()
h.kuku()
