#Rafaela Silva 
#Assignment 16

'''Description: Develop a function called is_prime that takes a positive integer as input and returns True if it is a prime number,
and False otherwise.Optimize the function to handle large input numbers efficiently'''

number = int(input("Enter positive integers: "))

def is_prime(number):
    if number <= 1: 
        return False
    
    if number == 2: 
        return True
    if number % 2 == 0: 
        return False
    
    for i in range(3,int(number ** 0.5) + 1, 2):   
        if number % i == 0: 
            return False
    return True

if number == True: 
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")
    


     