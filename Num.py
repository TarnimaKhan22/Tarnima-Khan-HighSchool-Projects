print("Command 1-4 is available:")
print("1: Addition")
print("2: Subtraction")
print ("3: Multiplication")
print("4; Division")


cn=int(input("Enter command number: "))
num1=int(input("Enter number 1: "))
num2=int(input ("Enter number 2: "))
if cn==1:
    print (num1+num2)
elif cn==2:
    print (numi-num2)
elif cn==3:
    print (num1*num2)
elif cn==4:
    print (num1/num2)
else:
    print("Error. Available command not used")