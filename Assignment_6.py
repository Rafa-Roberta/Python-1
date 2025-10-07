# Assignment 6
# Rafaela Silva

BRL = 5.35 
EUR = 0.91 

amout = float(input("Please, enter any amount in USD: "))
user_choice = input("Please, choose the currency pair for conversion (BRL or EUR): ").upper()

if user_choice not in ['BRL', 'EUR']:
    print("Error: Invalid currency choice. Please choose either 'BRL' or 'EUR'.")
    exit()  
    
elif user_choice == 'BRL':
        exchange_rate = 5.35 
        converted_amount = amout * exchange_rate
        print(f"The converted amount in BRL is: {converted_amount:.2f} BRL")
        
elif user_choice == 'EUR':
        exchange_rate = 0.91 
        converted_amount = amout * exchange_rate
        print(f"The converted amount in EUR is: {converted_amount:.2f} EUR")
        
