def Processarks (marks) :
    marks= [0]*20
    total = 0
    number_of_inputs = 20
    for i in range(20):
        mark_input = int(input("enter marks:"))
        if mark input > 0 and mark input <= 100:
            marks[i] = mark input
            total = total + mark_ input
    average_marks=total/20
    highest_mark = max(marks)
    highest_mark_index = marks.index(highest_mark)
    print ("The average mark is ", average_marks, "ar the highest mark is ")