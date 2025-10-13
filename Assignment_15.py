#Rafaela Silva
#Assignment 15

# Function to check if a string is a palindrome using recursion
def is_palindrome(i):
    i = i.replace(" ", "").lower()
    
    if len(i) <= 1:
        return True
    elif i[0] != i[-1]:
        return False
    else:
        return is_palindrome(i[1:-1])  

# Get user input
user_input = input("Please, enter a word or a phrase: ")
if is_palindrome(user_input):
    print("The input is a palindrome.")
else:
    print("The input is not a palindrome.")

        


        