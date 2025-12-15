from datetime import datetime
dob = input("Enter your birth date (mm/dd/yyyy): ")#ask the user for date of birth
try:
    birth_date = datetime.strptime(dob, "%m/%d/%Y") #convert the string to date format
    today = datetime.today()  #get today's date
    age = today.year - birth_date.year #calculate age
    if today < birth_date.replace(year=today.year):
        age = age - 1
    european_date = birth_date.strftime("%d/%m/%Y") #change date to European format
    print("\nAge:", age)
    print("Birthdate (European format):", european_date)
except:
    print("Invalid input! Please enter date as mm/dd/yyyy.")
