#local
def calculate_sum(num1, num2):
    total =  num1 + num2
    print(total)


calculate_sum(2,3)
#print(total)




#global
score = 0

def increase_score():
    global score
    score += 5
    print(score)

increase_score()
print(score)



#global vs local
name = "Alice"
def change_name():
    name = "Bob"
    print(name)

change_name()
print(name)


#modify global

money = 50
def earn_money():
    global money
    money += 20

print(money)
earn_money()
print(money)


#Final
balance = 1000

def deposit(amount):
    global balance
    balance = balance + amount

def withdraw(amount):
    global balance
    if balance >= amount:
        balance = balance - amount
    else:
        print("no money")

def check_balance():
    print(balance)

deposit(500)
check_balance()
withdraw(200)
check_balance()