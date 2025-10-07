#Assignment 3
#Rafaela Silva

#input 
weight_input = input("Enter your weight in kilograms: ")
height_input = input("Enter your height in meters: ")
weight = float(weight_input)
height = float(height_input)

#processing
bmi = weight / (height ** 2)

#output
print(f"Your BMI is: {bmi}")