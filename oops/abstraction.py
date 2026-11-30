
from abc import ABC, abstractmethod

class animal(ABC):

    @abstractmethod
    def sound(self):
        print("animals are kind in nature")
        pass

class dog(animal):
    def sound(self):
        print("the dog is bark")

obj = dog()
obj.sound()