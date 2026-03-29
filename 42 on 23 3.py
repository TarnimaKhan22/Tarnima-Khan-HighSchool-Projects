import datetime


class Character:
    #self._CharacterName string
    #self._DateOfBirth date
    #self._Intelligence real
    #self._Speed integer
    def __init__(self,NameC, DOBC, IntelligenceC, SpeedC):
        self.CharacterName = NameC
        self.DateOfBirth = DOBC
        self.Intelligence = IntelligenceC
        self.Speed = SpeedC

    def GetIntelligence(self):
        return self.Intelligence

    def GetName(self):
        return self.CharacterName

    def SetInteligence(self, Value):
        self.Intelligence = Value

    def Learn(self):
        self.Intelligence = self.Intelligence * 1.1

    def ReturnAge(self):
        return 2023 - self.DateOfBirth.year

FirstCharacter = Character("Royal",datetime.datetime(2019,1,1),70,30)
FirstCharacter.Learn()
print("The name: ",FirstCharacter.GetName()," The Age: ",FirstCharacter.ReturnAge()," And the Intelligence: ",FirstCharacter.GetIntelligence())

class MagicCharacter(Character):
    #self._Element string
    def __init__(self,ElementM, NameM, DOBM, IntelligenceM, SpeedM):
        self.Element = ElementM
        super().__init__(NameM,DOBM,IntelligenceM,SpeedM)

    def Learn(self):
        if self.Element == "fire" or self.Element == "water":
            super().SetInteligence(super().GetIntelligence()*1.2)
        elif self.Element == "earth":
            super().SetInteligence(super().GetIntelligence() * 1.3)
        else:
            super().SetInteligence(super().GetIntelligence() * 1.1)

FirstMagic = MagicCharacter("fire","Light",datetime.datetime(2018,3,3),75, 22)
FirstMagic.Learn()
print("The Name: ",FirstMagic.GetName()," the age: ",FirstMagic.ReturnAge()," and Intelligence ", FirstMagic.GetIntelligence())
