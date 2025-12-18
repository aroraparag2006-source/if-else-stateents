# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("The number is Even")
# else:
#     print("The number is Odd")

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print("Largest number is:", a)
# elif b >= a and b >= c:
#     print("Largest number is:", b)
# else:
#     print("Largest number is:", c)

# year = int(input("Enter a year: "))

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("Leap Year")
# else:
#     print("Not a leap year")

#percentage = int(input("Enter percentage: "))

#if percentage >= 90:
 #   print("Grade A")
#elif percentage >= 80:
 #   print("Grade B")
#elif percentage >= 70:
 #   print("Grade C")
#elif percentage >= 60:
#    print("Grade D")
#else:
 #   print("Grade F")

# ch = input("Enter a letter: ")

# if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' \
#    or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
#     print("Vowel")
# else:
#     print("Consonant")

# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# op = input("Enter operator (+, -, *, /): ")

# if op == '+':
#     print(a + b)
# elif op == '-':
#     print(a - b)
# elif op == '*':
#     print(a * b)
# elif op == '/':
#     if b != 0:
#         print(a / b)
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid operator")

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# username = input("Enter username: ")
# password = input("Enter password: ")

# if username == "admin" and password == "1234":
#     print("Login Successful")
# else:
#     print("Login Failed")


# a = float(input("Enter first side: "))
# b = float(input("Enter second side: "))
# c = float(input("Enter third side: "))

# if a + b > c and b + c > a and a + c > b:
#     print("Valid Triangle")
# else:
#     print("Invalid Triangle")

# weight = float(input("Enter weight in kilograms: "))
# height = float(input("Enter height in meters: "))

# bmi = weight / (height * height)

# print("BMI:", bmi)

# if bmi < 18.5:
#     print("Underweight")
# elif bmi < 25:
#     print("Normal weight")
# elif bmi < 30:
#     print("Overweight")
# else:
#     print("Obese")

# price = float(input("Enter product price: "))

# if price > 1000:
#     discount = price * 0.10
# elif price >= 500:
#     discount = price * 0.05
# else:
#     discount = 0

# final_price = price - discount
# print("Final Price:", final_price)


# month = input("Enter month name: ").lower()
# year = int(input("Enter year: "))

# if month in ["january", "march", "may", "july", "august", "october", "december"]:
#     print("31 days")
# elif month in ["april", "june", "september", "november"]:
#     print("30 days")
# elif month == "february":
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         print("29 days (Leap Year)")
#     else:
#         print("28 days")
# else:
#     print("Invalid month name")

# balance = 5000  

# print("Welcome to the ATM")
# print("1. Check Balance")
# print("2. Deposit Money")
# print("3. Withdraw Money")

# choice = int(input("Enter your choice (1/2/3): "))

# if choice == 1:
#     print("Your current balance is:", balance)
# elif choice == 2:
#     amount = float(input("Enter amount to deposit: "))
#     if amount > 0:
#         balance += amount
#         print("Deposit successful. New balance:", balance)
#     else:
#         print("Invalid amount")
# elif choice == 3:
#     amount = float(input("Enter amount to withdraw: "))
#     if amount > 0:
#         if amount <= balance:
#             balance -= amount
#             print("Withdrawal successful. New balance:", balance)
#         else:
#             print("Insufficient balance")
#     else:
#         print("Invalid amount")
# else:
#     print("Invalid choice")


# age = int(input("Enter age: "))

# if 0 <= age <= 1:
#     print("Infant")
# elif 2 <= age <= 4:
#     print("Toddler")
# elif 5 <= age <= 12:
#     print("Child")
# elif 13 <= age <= 19:
#     print("Teenager")
# elif 20 <= age <= 59:
#     print("Adult")
# elif age >= 60:
#     print("Senior")
# else:
#     print("Invalid age")

#num = int(input("Enter a number (1-7): "))

#if num == 1:
 #   print("Monday")
#elif num == 2:
 #   print("Tuesday")
#elif num == 3:
#    print("Wednesday")
#elif num == 4:
 #   print("Thursday")
#elif num == 5:
 #   print("Friday")
#elif num == 6:
 #   print("Saturday")
#elif num == 7:
 #   print("Sunday")
#else:
#    print("Invalid input")
