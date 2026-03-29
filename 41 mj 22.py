#1
Players = [[""]*2 for i in range(11)]

def ReadHighScore():
    global Players
    try:
        File = open("HighScore.txt",'r')
        for i in range(10):
            Players[i][0] = File.readline().strip()
            Players[i][1] = int(File.readline().strip())
        File.close()
    except IOError:
        print("File not found")

def OutputHighScore():
    for i in range(11):
        print(Players[i][0] + " " + str(Players[i][1]))

ReadHighScore()
OutputHighScore()


Username = input("Enter Name: ")
while len(Username) != 3:
    Username = input("Enter Name: ")
Score = int(input("Enter Score: "))
while Score <= 1 and Score >= 100000:
    Score = int(input("Enter Score: "))

def Arrange(Username, Score):
    global Players
    for i in range (11):
        if Players[i][0] == "":
            Players[i][0] = Username
            Players[i][1] = Score
    for i in range(1,11):
        Tempname = Players[i][0]
        Tempscore = Players[i][1]
        while i > 0 and Players[i-1][1]< int(Tempscore):
            Players[i][0] = Players[i-1][0]
            Players[i][1]= Players[i-1][1]
            i -=1
            Players[i][0] = Tempname
            Players[i][1] = Tempscore

print("Before")
OutputHighScore()
Arrange(Username,Score)
print("After")
OutputHighScore()

def WriteTopTen():
    global Players
    File = open("NewHighScore.txt",'w')
    for i in range(11):
        File.write(str(Players[i][0])+'\n')
        File.write(str(Players[i][1]) + '\n')
WriteTopTen()


#2
class Balloon:
    def __init__(self, PDefenceItem, PColour):
        self.__Health = 100
        self.__Colour = PColour
        self.__DefenceItem = PDefenceItem

    def GetDefenceItem(self):
        return self.__DefenceItem

    def ChangeHealth(self, Change):
        self.__Health = self.__Health + Change

    def CheckHealth(self):
        if self.__Health <= 0:
            return True
        else:
            return False

Method = input("Enter balloon defence method ")
Colour = input("Enter the balloon colour ")
Balloon1 = Balloon(Method, Colour)

def Defend(MyBalloon):
    Strength = int(input("Enter the strength of opponent"))
    MyBalloon.ChangeHealth(-Strength)
    print("You defended with ", str(MyBalloon.GetDefenceItem()))
    if MyBalloon.CheckHealth() == True:
        print("Defence failed")
    else:
        print("Defence succeeded")
    return MyBalloon

Balloon1 = Defend(Balloon1)

#3
Queue = ['' for i in range(10)]
Head = 0
Tail = 0
NumberOfItems = 0

def Enqueue(InputData):
    global Queue,Head,Tail,NumberOfItems
    if NumberOfItems >= len(Queue):
        return False
    Queue[Tail] = InputData
    if Tail >= 9:
        Tail = 0
    else:
        Tail += 1
    NumberOfItems += 1
    return True

def Dequeue():
    global Queue,Head,Tail,NumberOfItems
    if NumberOfItems == 0:
        return False
    else:
        ReturnValue = Queue[Head]
        Head += 1
        if Head == Tail or Head >= 9:
            Head = 0
        NumberOfItems -= 1
        return ReturnValue

for x in range(0, 11):
    InputString = input("Enter a string")
    Successful = Enqueue(InputString)
    if Successful:
        print("Success")
    else:
        print("Unsuccessful")
print("Dequeue values are: ")
print(Dequeue())
print(Dequeue())