# Assignment 5
# Rafaela Silva


time_duration = float(input("Enter the time duration in hours: "))

if time_duration <= 0:
    print("Error: Please enter a non-negative number for the time duration.")
else:
    conversion_to_minutes = time_duration * 60
    conversion_to_seconds = time_duration * 3600
    print(f"The time duration in minutes is: {conversion_to_minutes} minutes")
    print(f"The time duration in seconds is: {conversion_to_seconds} seconds")

