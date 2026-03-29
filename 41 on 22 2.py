class Card:
    #Private attribute self.Number Integer
    #Private attribute self.Color String
    def __init__(self,NumP, ColorP):
            self.Number = NumP
            self.Color = ColorP

    def GetNumber(self):
        return self.Number

    def GetColor(self):
        return self.Color

onered =  Card(1,"red")
twored =  Card(2,"red")
threered =  Card(3,"red")
fourred =  Card(4,"red")
fixered =  Card(5,"red")
oneblue = Card(1,"blue")
twoblue = Card(2,"blue")
threeblue = Card(3,"blue")
fourblue = Card(4,"blue")
fiveblue = Card(5,"blue")
oneyellow = Card(1,"yellow")
twoyellow = Card(2,"yellow")
threeyellow = Card(3,"yellow")
fouryellow = Card(4,"yellow")
fiveyellow = Card(5,"yellow")

class Hand():
    #Private Attribute self.Cards Array of Card
    #Private Attribute self.FirstCard Integer
    #Private Attribute self.NumberCards Integer
    def __init__(self,Cards1,Cards2,Cards3,Cards4,Cards5):
        self.Cards = []
        self.Cards.append(Cards1)
        self.Cards.append(Cards2)
        self.Cards.append(Cards3)
        self.Cards.append(Cards4)
        self.Cards.append(Cards5)

        self.FirstCard = 0
        self.NumberCards = 5

    def GetCard(self,Index):
        return self.Cards[Index]

Player1 = Hand(onered, twored, threered,fourred,oneyellow)
Player2 = Hand(twoyellow, threeyellow, fouryellow,fiveyellow, oneblue)

def CalculateValue(Player):
    score = 0
    for count in range(0,4):
        CardGot = Player.GetCard(count)
        score = score + int(CardGot.GetNumber())
        color = CardGot.GetColor()
        if color == "red":
            score = score + 5
        elif color == "blue":
            score = score + 10
        else:
            score = score + 15
    return score

CalculateValue(Player1)
CalculateValue(Player2)
if CalculateValue(Player1)> CalculateValue(Player2):
    print("Player 1 wins")
else:
    print("Playerr 2 wins")