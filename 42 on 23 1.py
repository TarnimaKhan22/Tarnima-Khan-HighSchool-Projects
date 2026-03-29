StackVowel = [] # Array of 100 elements of String
StackConsonant = [] # Array of 100 elements of String

global VowelTop
global ConsonantTop
VowelTop = 0 # Integer
ConsonantTop = 0 # Integer

def PushData(Letter):
    global VowelTop, ConsonantTop, StackConsonant, StackVowel

    if Letter == 'a' or Letter == 'e' or Letter == 'i' or Letter == "o" or Letter == "u":
        if VowelTop== 100:
            print("Stack Full")
        else:
            StackVowel.append(Letter)
            VowelTop +=1

    else:
        if ConsonantTop == 100:
            print("Stack Full")
        else:
            StackConsonant.append(Letter)
            ConsonantTop +=1

def ReadData():
    try:
        File = open("StackData.txt")
        for line in File:
            PushData(line.strip())
        File.close()
    except IOError:
        print("No File found")


def PopVowel():
    global VowelTop, StackVowel
    if VowelTop-1 >= 0:
        VowelTop -= 1
        Value = StackVowel[VowelTop]
        del StackVowel[-1]
        return Value
    else:
        return "No Data"


def PopConsonant():
    global ConsonantTop, StackConsonant
    if ConsonantTop-1 >= 0:
        ConsonantTop -= 1
        Value = StackConsonant[ConsonantTop]
        del StackConsonant[-1]
        return Value
    else:
        return "No Data"

ReadData()
Store = ""
for i in range(5):
    EnterLetter = input("Enter a Vowel or Consonant: ")
    if EnterLetter == "Vowel":
        Store = Store + PopVowel()
    elif EnterLetter == "Consonant":
        Store = Store + PopConsonant()
print(Store)
