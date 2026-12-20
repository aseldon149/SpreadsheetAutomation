
from datetime import datetime

# Display the application name
print("antsel4297 Spreadsheet Automation Menu")

# Display the menu options
print("1. Input Data")
print("2. View Current Data")
print("3. Generate Report")

# The next line retrieves the inputted option and stores it into the variable called userChoice.
userChoice = input("Please select an option: ")

# Display the selected option and current date and time
print("You selected option:", userChoice)
print("The time and date is", str(datetime.now()))
