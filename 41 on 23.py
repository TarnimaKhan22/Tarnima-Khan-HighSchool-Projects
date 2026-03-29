#1
def mid(string, start, end):
    return string[start:start+ end]


def iterative_vowel(value):
    total = 0
    length_string = len(value)
    for x in range (0,length_string):
        first_character = mid(value,0,1)
        if first_character == 'a' or first_character == 'e' or first_character == 'i' or first_character == 'o' or first_character == 'u':
            total = total + 1
        value = mid(value,1,len(value)-1)
    return total

print(iterative_vowel('house'))

def recursive_vowel(value):
    if len(value) == 0:
        return 0
    else:
        first_character = value[0]
    if first_character == 'a' or first_character == 'e' or first_character == 'i' or first_character == 'o' or first_character == 'u':
            return 1+ recursive_vowel(value[1:len(value)])
    else:
        return recursive_vowel(value[1:len(value)])

print(recursive_vowel('imagine'))


#2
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
        file = open("QueueData.txt", 'r')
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

records = [] #50 elements of the type recorddata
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
        for i in range(0,number_records):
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


#3
class Character:
    #self.XPosition integer
    #self.YPosition integer

    def __init__(self,name,X,Y):
        self.Name = name
        self.XPosition = X
        self.YPosition = Y

    def get_X_Position(self):
        return self.XPosition

    def get_Y_Position(self):
        return self.YPosition

    def set_X_Position(self,value):
        self.XPosition = self.XPosition + value
        if self.XPosition> 10000:
            self.XPosition = 10000
        if self.XPosition < 0 :
            self.XPosition = 0

    def set_Y_Position(self,value):
        self.YPosition = self.YPosition + value
        if self.YPosition> 10000:
            self.YPosition = 10000
        if self.YPosition < 0 :
            self.YPosition = 0


    def move(self,direction):
        if direction == "up":
            self.set_Y_Position(10)
        if direction == "down":
            self.set_Y_Position(-10)
        if direction == "left":
            self.set_X_Position(-10)
        if direction == "right":
            self.set_X_Position(10)

jack = Character("Jack", 50, 50)

class bike_Character(Character):
    def __init__(self, name, X, Y):
        super().__init__(self,name,X,Y)

    def move(self, direction):
        if direction == "up":
            super().set_Y_Position(20)
        if direction == "down":
            super().set_Y_Position(-20)
        if direction == "left":
            super().set_X_Position(-20)
        if direction == "right":
            super().set_X_Position(20)

karla = bike_Character("Karla",100,50)

Char = input("Input character name: ")
Direction = input("Input the direction: ")
if Char == 'jack':
    jack.move(Direction)
    print("Jack's new position is ", jack.get_X_Position()," ", jack.get_Y_Position())
if Char == 'karla':
    karla.move(Direction)
    print("Karla's new position is ", karla.get_X_Position()," ", karla.get_Y_Position() )