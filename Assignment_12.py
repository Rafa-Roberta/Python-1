#Assignment 12
#Rafaela Silva

print("Please, enter a number of desired rows for the triangle!")
user_input_rows = input("Enter the number of rows here:")

while not user_input_rows.isdigit() or int(user_input_rows) <= 0:
    print("Invalid input. Please enter only a integer:")
    user_input_rows = input("Enter the number of rows here:")

print("Please, enter the character you want to use for the triangle!")
user_input_char = input("Enter the character here:")

number_of_rows = int(user_input_rows)
character = user_input_char[0]  

print("Here is your triangle:")
for i in range(1, number_of_rows + 1):
    print(character * i)
    
    