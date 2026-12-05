
class Animal:
    def domestic(self):
        print(" all are doemstic animal")

class cat(Animal):
    def meown(self):
        print("meown")
        
class hen(Animal):
    def kuku(self):
        print("kukuku")

class cow(cat,hen):
    def milk(self):
        print('cow gives milk')

# c = cat()
# h = hen()
# c.domestic()
# c.meown()
# h.kuku()
c = cow()
print(cow.mro())