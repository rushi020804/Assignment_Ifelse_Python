#Printing weekdays



num = int (input("Enter the number from 0 to 6 :"))

day = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

if 0 <= num <=6 :
    print("the day is ",day[num])

else:
    print("Enter valid input")
