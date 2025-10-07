#Assignment 11
#Rafaela Silva 


print("Please,enter a positive integer!")
user_input = input("Enter the number here:")

#validate de input and make sure to repeat until the ysar enter a number 

while not user_input.isdigit() or int(user_input) <= 0:
    print("Invalid input. Please enter a positive integer:")
    user_input = input("Enter the number here:")
    
#convert the input in an integer 

number = int(user_input)

print("Collatz sequence:")
print(number)
#generate the collatz sequence
while number != 1:
    print(number, end=" -> ")
    if number % 2 == 0: #if the number is even
        number = number // 2
    else:
        number = number * 3 + 1
    print(number)  
    
