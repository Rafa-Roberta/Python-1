#Assignment 13
#Rafaela Silva 

print("Please, enter a word or a phrase: ")
user_input = input()
user_input = user_input.replace(" ", "").lower()
is_palindrome = True
length = len(user_input)

for i in range(length // 2):
    if user_input[i] != user_input[length - 1 - i]:
        is_palindrome = False
        break
    
if is_palindrome:
    print("The input is a palindrome.")
else:
    print("The input is not a palindrome.")     
    


