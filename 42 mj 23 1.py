global Animal
Animal = ["horse","lion","rabbit","mouse","bird","deer","whale","elephant","kangaroo","tiger"]

def MID(string, start, quantity):
    value = ""
    for i in range(start,quantity):
        value = value + string[i]
    return value

def SortDescending():
    global Animal
    ArrayLength = len(Animal)
    for x in range(0,ArrayLength):
        for y in range(0,ArrayLength-x-1):
            if MID(Animal[y],0,1)< MID(Animal[y+1],0,1):
                Temp = Animal[y]
                Animal[y] = Animal[y+1]
                Animal[y+1]= Temp

SortDescending()
for i in range(0, len(Animal)):
    print(Animal[i])