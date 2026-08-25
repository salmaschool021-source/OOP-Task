#availiblespots is spotOpen
#Total is total capacity
class Garage_Managment:
    def __init__(self,spotOpen,Total):
        self.__Spots=spotOpen
        self.__totalSpots=Total
    def add_car(self,number):
        if self.__Spots<number and number>0:
            l=number-self.__Spots
            print(f"parked {self.__Spots} cars {l} cars couldnt park")
            self.__Spots=0
        else:
            print(f"Parked {number} Car/s")
            self.__Spots-=number
    def remove_car(self,number):
        taken=self.__totalSpots-self.__Spots
        if number>0 and taken>=number:
            print(f"{number} car/s got out")
            self.__Spots+=number
        else:
            print("Invalid")
    def park_car(self):
        if self.__Spots>=1:
            print("Car Parked succefully")
            self.__Spots-=1
        else:
            print("There is no space")
    def display_available_spots(self):
        return self.__Spots
#Example
bytna=Garage_Managment(15,30)
bytna.add_car(3)
print(bytna.display_available_spots())
bytna.add_car(50)
bytna.remove_car(20)
bytna.remove_car(5)
print(bytna.display_available_spots())
bytna.add_car(18)
print(bytna.display_available_spots())
bytna.park_car()
