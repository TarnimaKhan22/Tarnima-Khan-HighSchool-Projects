DataArray = []*100 # 100 elements of Integer

def ReadFile():
    try:
        File = open("IntegerData.txt",'r')
        for line in File:
            DataArray.append(int(line.strip()))
    except IOError:
        print("File Not Found")

def FindValues():
    count = 0
    SearchValue = int(input("Enter a whole number between 1 too 100: "))
    while SearchValue<1 or SearchValue>100:
        SearchValue = int(input("Enter a whole number between 1 too 100: "))

    for i in range(len(DataArray)):
        if DataArray[i] == SearchValue:
            count +=1
    return count

ReadFile()
print("The number of times number input appears in the array" ,FindValues())

def BubbleSort(Array):
    for i in range(len(Array)-1):
        for j in range(len(Array)-1):
            if Array[j] > Array[j +1]:
                temp = Array[j]
                Array[j]= Array[j+1]
                Array[j+1]= temp
    return Array

BubbleSort(DataArray)
