#Assignment 7
#Rafaela Silva


year = input("Please, enter random year: ")

if not year.isdigit():
    print("Invalid input. Please enter a numeric year.")
else:
    year = int(year)
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")