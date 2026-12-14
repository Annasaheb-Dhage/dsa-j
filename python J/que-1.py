
#Student mark analyzer
#Function to calculate average 
def average(mark):
    return sum(mark)/len(mark)

#Accept number of students
n=int(input("Enter number of students : "))

students = {}

#Accept student details using loop
for i in range(n):
    name=input("Enter student name: ")

    #Listr comprehension to accept marks 
    marks=[int(input("Enter marks: ")) for j in range(3)]

    students[name] = marks

#Display student analysis 
for name, marks in students.items():

    #call average function 
    avg=average(marks)

    print("\nName : ",name)
    print("Marks : ",marks)
    print("Average: ",avg)

    #conditiona statement for distinction
    if avg > 75:
        print("Distinction")
    else:
        print("No Distinction")

#List comprehension to collect all marks 
all_marks = [m for marks in students.values() for m in marks]

#Display highest, lowest and overall average
print("\nHighest Marks : ",max(all_marks))
print("Lowest Marks : ",min(all_marks))
print("Overall Average : ",average(all_marks))