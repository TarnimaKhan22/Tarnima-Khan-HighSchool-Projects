#1
DataArray = []*25

try:
    DataFile = open("Data.txt",'r')
    for line in DataFile:
        DataArray.append(int(line.strip()))
    DataFile.close()
except IOError:
    print("File not found")

def PrintArray(DataArray):
    output = ""
    for i in range(len(DataArray)):
        output = output + " " +str(DataArray[i])
    print(output)

PrintArray(DataArray)

def linearSearch(DataArray, DataValue):
    count = 0
    for i in range(len(DataArray)):
        if DataArray[i] == DataValue:
            count+=1
    return count

Value = int(input("Enter a whole number: "))
while (Value<0 and Value>100) :
    Value = int(input("Enter a whole number: "))
print("The number ",Value, " is found ", linearSearch(DataArray,Value))


#2
class Vehicle:
    def __init__(self,IDp,MaxSpeedp,IncreaseAmountp):
        self.ID = IDp
        self.MaxSpeed = MaxSpeedp
        self.CurrentSpeed = 0
        self.IncreaseAmount = IncreaseAmountp
        self.HorizontalPosition = 0

    def GetCurrentSpeed(self):
        return self.CurrentSpeed
    def GetIncreaseAmount(self):
        return self.IncreaseAmount
    def GetHorizontalPosition(self):
        return self.HorizontalPosition
    def GetMaxSpeed(self):
        return self.MaxSpeed

    def SetCurrentSpeed(self, CS):
        self.CurrentSpeed = CS
    def SetHorizontalPosition(self,HP):
        self.HorizontalPosition = HP

    def IncreaseSpeed(self):
        self.CurrentSpeed = self.CurrentSpeed + self.IncreaseAmount
        if self.CurrentSpeed > self.MaxSpeed:
            self.CurrentSpeed = self.MaxSpeed
        self.HorizontalPosition = self.HorizontalPosition + self.CurrentSpeed

    def Outputcurrentposition(self):
        print(Vehicle.GetHorizontalPosition(self))
        print(Vehicle.GetCurrentSpeed(self))

class Helicopter:
    def __init__(self, IDP, MaxSpeedP, IncreaseAmountP, VertChangeP, MaxHeightP):
        Vehicle.__init__(self,IDP,MaxSpeedP,IncreaseAmountP)
        self.VerticalChange = VertChangeP
        self.MaxHeight = MaxHeightP
        self.VerticalPosition = 0

    def IncreaseSpeed(self):
        self.VerticalPosition = self.VerticalChange + self.VerticalPosition
        if self.VerticalPosition > self.MaxHeight:
            self.VerticalPosition = self.MaxHeight
        Vehicle.SetCurrentSpeed(self, Vehicle.GetCurrentSpeed(self)+ Vehicle.GetIncreaseAmount(self))
        if (Vehicle.GetCurrentSpeed(self) > Vehicle.GetMaxSpeed(self)):
            Vehicle.SetCurrentSpeed(self,Vehicle.GetMaxSpeed(self))
        Vehicle.SetHorizontalPosition(self, Vehicle.GetCurrentSpeed(self) + Vehicle.GetHorizontalPosition(self))

    def Outputcurrentposition(self):
        print(Vehicle.GetHorizontalPosition(self))
        print(Vehicle.GetCurrentSpeed(self))
        print(self.VerticalPosition)

Car = Vehicle("Tiger", 100, 20)
Heli = Helicopter("Lion", 350, 40, 3 , 100)
Car.IncreaseSpeed()
Car.IncreaseSpeed()
Car.Outputcurrentposition()
print(" ")
Heli.IncreaseSpeed()
Heli.IncreaseSpeed()
Heli.Outputcurrentposition()


# 3

Animal = []
Color = []
AnimalTopPointer = 0
ColourTopPointer = 0

def PushAnimal(DataToPush):
    global AnimalTopPointer
    if AnimalTopPointer == 20:
        return False
    else:
        Animal.append(DataToPush)
        AnimalTopPointer +=1
        return True
def PopAnimal():
    global AnimalTopPointer
    if AnimalTopPointer == 0:
        return ""
    else:
        ReturnData = Animal[AnimalTopPointer-1]
        AnimalTopPointer -=1
        return ReturnData

def PushColor(DataToPush):
    global ColourTopPointer
    if ColourTopPointer == 10:
        return False
    else:
        Color.append(DataToPush)
        ColourTopPointer +=1
        return True
def PopColor():
    global ColourTopPointer
    if ColourTopPointer == 0:
        return ""
    else:
        ReturnData = Color[ColourTopPointer-1]
        ColourTopPointer -=1
        return ReturnData

def ReadData():
    global AnimalTopPointer, ColourTopPointer
    try:
        AnimalFile = open("AnimalData.txt",'r')
        for line in AnimalFile:
            PushAnimal(line.strip())
        AnimalFile.close()

        ColorFile = open("ColourData.txt", 'r')
        for line in ColorFile:
            PushColor(line.strip())
        ColorFile.close()

    except IOError:
        print("File Not Found")

def OutputItems():
    global AnimalTopPointer, ColourTopPointer
    AnimalReturned = PopAnimal()
    ColorReturned = PopColor()

    if ColorReturned == "":
        print("No Color")
        print(AnimalReturned)
    else:
        if AnimalReturned == "":
            print("No animal")
            print(ColorReturned)
        else:
            print(ColorReturned + " " + AnimalReturned)

ReadData()
OutputItems()
OutputItems()
OutputItems()
OutputItems()