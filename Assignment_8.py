#Assignment_8.py
#Rafaela Silva



mark = float(input("Please, enter your mark: "))

if mark < 0 or mark > 100:
    print("Invalid mark. Please enter a mark between 0 and 100.")

elif mark >= 90:
    print("Your grade is A.")
elif mark >= 80:
    print("Your grade is B.")
elif mark >= 70:
    print("Your grade is C.")
elif mark >= 60:
    print("Your grade is D.")
else:
    print("Your grade is F.")