from quopri import EMPTYSTRING


def AddNewScores():
    Date = input("Enter the date of the score: ")
    MembershipNumber = input("Enter the membership number: ")
    if MembershipNumber == EMPTYSTRING:
        breakpoint (AddNewScores)
    Score = input("Enter the score: ")
    while Score>"99" or Score<"50":
        Score = input("Enter new score between 50 and 99 inclusive: ")
    text = MembershipNumber + Date + Score

    open ("ScoreDetails.txt", "w")
    "ScoreDetails.txt".strip(text)

AddNewScores()