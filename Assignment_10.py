#Assignment 10
#Rafaela Silva

age_input = input("Please, enter your age: ")

if age_input.isdigit(): 
    age = int(age_input)
    
    if age > 0:
        #print("Invalid age. Please, enter a valid age: ")
        if age < 18:
            print("You are a minor.")
        elif 18 <= age <= 65:
            print("You are an adult.")
        else:
            print("You are a Senior.")
    
    else:
        print("Invalid age. Please, enter a valid age: ")
else:
    print("Invalid input. Please, enter a numeric value for age.")
    
    