class SaleData:
    def __init__(self,idp,quantityp):
        self.ID = idp
        self.Quantity = quantityp

CircleQueue = []
global Head
global Tail
global NumberOfItems

Head = 0
Tail = 0
NumberOfItems = 0
for i in range (0,5):
    CircleQueue.append(SaleData("",-1))

def Enqueue(NewRecord):
    global NumberOfItems, Tail
    if NumberOfItems == 5:
        return -1
    else:
        CircleQueue[Tail] = NewRecord
        if Tail == 4:
            Tail = 0
        else:
            Tail +=1
        NumberOfItems +=1

def Dequeue():
    global Head, NumberOfItems, Tail
    RecordRemoved= SaleData("",-1)
    if NumberOfItems != 0:
        RecordRemoved = CircleQueue[Head]
        NumberOfItems -=1
        if Head == 4:
            Head = 0
        else:
            Head += 1
    return RecordRemoved

def EnterRecord():
    Id = input("Enter ID: ")
    QUANTITY = input("Enter quantity: ")
    Record= SaleData(Id,QUANTITY)
    if Enqueue(Record) == -1:
        print("Full")
    else:
        print("Stored")



EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
ReturnValue = Dequeue()
if ReturnValue.ID == "":
    print("No Item")
else:
    print(ReturnValue.ID," ",ReturnValue.Quantity)
EnterRecord()
for i in range(0,5):
    print(CircleQueue[i].ID," ",CircleQueue[i].Quantity)
