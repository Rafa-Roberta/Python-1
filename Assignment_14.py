#Rafaela Silva 
#Assignment 14

base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent number: "))

# Function to calculate power
def power(base, exponent):
    input_value = base ** exponent
    return input_value

# Calculate and display the result
result = power(base, exponent)
print(f"{base} raised to the power of {exponent} is {result}.")

