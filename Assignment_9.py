#Assignment_9
#Rafaela Silva


single_char = input("Please, enter a single character: ")

if len(single_char) != 1 or not single_char.isalpha():
    print("Invalid input, please enter a single letter.")
    
else:
    char = single_char.lower()
    
    if char in 'aeiou':
        print(f"{single_char} is a vowel.")
    else:
        print(f"{single_char} is a consonant.")
        
