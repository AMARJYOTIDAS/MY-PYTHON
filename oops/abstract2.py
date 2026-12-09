
#abstract mthod is used to protect data from unauthorized access

from abc import ABC, abstractmethod

class vehicle(ABC):

    @abstractmethod
    def start(self):
           print("vehicles are used for transportation")
           pass
    @abstractmethod
    def stop(self):
           pass

class car(vehicle):
      def start(self):
            print("start the car")
      def stop(self):
            print("stop the car")


class bike(vehicle):
      def start(self):
            print('start the bike')
      def stop(self):
            print("stop the bike")


c = car()
b = bike()
c.start()
c.stop()
b.start()
b.stop()