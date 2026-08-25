class car:
    def __init__(self,barnd,statusC):
        self.brand=barnd
        self.statusc=statusC
    def drive(self):
        if self.statusc!="driving":
            print("Driving the car")
        else:
            print("Car is Already driving")
    def show_info(self):
        print(f"the brand is {self.brand}")
class battery:
    def __init__(self,statusB,consumption):
        self.statusb=statusB
        self.comsuption=consumption
    def Charge(self):
        if self.statusb =="Charging":
            print("Battery is already Charging")
        else:
            print("Battery is charging")
    def check_range(self,current):
        if current>0:
            r=current*self.comsuption
            print(f"estimated remaining range {r}")
        else:
            print("invalid")
class Electric_Car(car,battery):
    def __init__(self, barnd, statusC, statusB, consumption):
        car.__init__(self, barnd, statusC)
        battery.__init__(self,statusB, consumption )

        
