class queue:
    def __init__(self) :
        self. queue=["","","","","","","","","",""]
        self.headpointer=0
        self. tailpointen=0
        self.length=10

    def engueue (self, b):
        while self headpointers<9 or self.tailpointers>9:
            self. queue[tailpointer]=b
            self.tailpointer=self.tailpointer+1
        self. tailpointer = 0

    def degueue (seLf):
        while headpointers>9 or tailpointers<9:
            self.queue [headpointer]=""
            self.headpointer=self.headpointer +1
        self.headpointer = 0
x= queue("","","","","","","","","","")
x.enqueue (89)
print(x.queue)