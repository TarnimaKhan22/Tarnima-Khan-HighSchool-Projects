class Employee:
    def __init__(self, employeeNumP, hourlyP, jobTP):
        self.__HourlyPay = hourlyP
        self.__EmployeeNumber = employeeNumP.strip()
        self.__JobTitle = jobTP.strip()
        self.__PayYear2022 = [0.0 for _ in range(52)]

    def GetEmployeeNumber(self):
        return self.__EmployeeNumber

    def SetPay(self, week, hours):
        self.__PayYear2022[week - 1] = hours * self.__HourlyPay

    def GetTotalPay(self):
        TotalPay = 0
        for i in range(52):
            TotalPay += self.__PayYear2022[i]
        return TotalPay


class Manager(Employee):
    def __init__(self, employeeNumP, hourlyP, jobTP, bonusP):
        super().__init__(employeeNumP, hourlyP, jobTP)
        self.__BonusValue = bonusP

    def SetPay(self, week, hours):
        hours = hours * (1 + (self.__BonusValue / 100))
        super().SetPay(week, hours)


EmployeeArray = []
try:
    file = open("Employees.txt", 'r')
    for i in range(8):  # could use while True and check EOF
        pay = float(file.readline())
        ID = file.readline().strip()
        Temp = file.readline()
        try:
            Bonus = float(Temp)
            Title = file.readline().strip()
            EmployeeArray.append(Manager(ID, pay, Title, Bonus))
        except ValueError:
            Title = Temp.strip()
            EmployeeArray.append(Employee(ID, pay, Title))
    file.close()
except IOError:
    print("not found")


def EnterHours():
    try:
        file = open("HoursWeek1.txt", 'r')
        for _ in range(8):  # or while not EOF
            ENum = file.readline().strip()
            Hours = float(file.readline())
            for i in range(0,8):
                if EmployeeArray[i].GetEmployeeNumber() == ENum:
                    EmployeeArray[i].SetPay(1, Hours)
                    break
        file.close()
    except IOError:
        print("no file")


EnterHours()
for i in range(0,8):
    print(EmployeeArray[i].GetEmployeeNumber(), EmployeeArray[i].GetTotalPay())
