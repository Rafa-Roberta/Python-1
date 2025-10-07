#Assignment 1
#Rafaela Silva 

# input section below 

principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the interest rate (in percentage): "))
time = float(input("Enter the time period (in years): "))


# processing section below

simple_interest = (principal * rate * time) / 100

# output section below

print(f"The simple interest is: ", simple_interest)
#or print(f"The simple interest is: {simple_interest}")
