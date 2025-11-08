
#Days of the months 


Months = int(input("Enter The number between 1 to 12:"))

month = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

if 1 <= Months <= 12:
    name = month[Months - 1]
    if Months in (1, 3, 5, 7, 8, 10, 12):
        print(name, "has 31 days.")
    elif Months in (4, 6, 9, 11):
        print(name, "has 30 days.")
    else:
        print(name, "has 28 or 29 days.")
else:
    print("Enter a valid input.")

