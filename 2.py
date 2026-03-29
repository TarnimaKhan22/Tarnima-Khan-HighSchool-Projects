global queue #string 50 element
global head
global tail
queue = []
head = -1
tail = 0

def enqueue(value):
    global tail, head, queue
    if tail == 50:
        print("full")
    else:
        queue.append(value)
        tail += 1
        if head == -1:
            head = 0

def dequeue():
    global tail, head, queue
    if head == -1 or head == tail:
        print("empty")
        return "empty"
    else:
        print(queue[head])
        head +=1


def read_data():
    try:
        file = open("QueueData.txt",'r')
        for line in file:
            enqueue(line.strip())
        file.close()
    except IOError:
        print("no file")

class recorddata:
    #self._ID string
    #self.total integer
    def __init__(self,IDP, totalP):
        self._ID = IDP
        self._Total = totalP
    def SetID(self,value):
        self._ID = value
    def getID(self):
        return self._ID
    def SetTotal(self,value):
        self._Total= value
    def getTotal(self):
        return self._Total

records = []
number_records= 0

def total_data():
    global records, number_records
    data_accessed = dequeue()
    flag = False
    if number_records == 0 :
        records.append(recorddata(data_accessed,1))
        number_records += 1
        flag = True
    else:
        for i in range(0,number_records-1):
            if records[i].getID() == data_accessed:
                records[i].SetTotal(records[i].getTotal()+1)
                flag = True
    if flag == False:
        records.append(recorddata(data_accessed,1))
        number_records +=1

def output_records():
    for i in range(0,number_records):
        print("ID ",records[i].getID()," Total ", records[i].getTotal())

read_data()
while head != tail:
    total_data()
output_records()