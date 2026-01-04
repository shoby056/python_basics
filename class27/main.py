from abc import ABC,abstractmethod
class Car(ABC):
    def Show(self):
        print("Every car have 4 wheels")
    @abstractmethod
    def Speed(self):
        pass
class Bmw(Car):
    def Speed(self):
        print("speed is 180 km/h")
class carolla(Car):
    def Speed(self):
        print("speed is 120 km/h")
        

obj1=Bmw()
obj1.Show()
obj1.Speed()

obj2=carolla()
obj2.Show()
obj2.Speed()