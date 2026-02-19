#1. Write a program that takes a list of numbers and prints all prime numbers in the list using loops. Do not use any built-in prime-checking functions.

# Answer 
#Program to print prime numbers from a list

numbers = [10, 3, 5, 7, 12, 13, 17, 20]

print("Prime numbers in the list are:")

for num in numbers:
    if num > 1:   # Prime numbers are greater than 1
        is_prime = True
        
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        
        if is_prime:
            print(num)


#2. Write a program that generates a multiplication table (1–10) in matrix format using nested loops. 

# Answer
# Program to print multiplication table (1–10) in matrix format

for i in range(1, 11):          # Rows
    for j in range(1, 11):      # Columns
        print(i * j, end="\t")  # Print product with tab space
    print()                     # Move to next line after each row


#3. Write a user-defined function that accepts a list of integers and returns: 
#• Count of even numbers 
#• Sum of odd numbers 
#Use loops and conditional statements inside the function.

# Answer
# Program to count even numbers and sum odd numbers in a list
# User-defined function
def analyze_numbers(numbers):
    even_count = 0
    odd_sum = 0
    
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_sum += num
            
    return even_count, odd_sum


# Example list
nums = [1, 2, 3, 4, 5, 6, 7]

# Function call
even_count, odd_sum = analyze_numbers(nums)

print("Count of even numbers:", even_count)
print("Sum of odd numbers:", odd_sum)


#4. Create a function that calculates simple interest. 
# Use default arguments for rate and time. Demonstrate calling the function using both positional and keyword arguments

# Answer
# Function to calculate Simple Interest
def simple_interest(principal, rate=5, time=2):
    si = (principal * rate * time) / 100
    return si


# Calling using positional arguments
result1 = simple_interest(1000)
print("Simple Interest (Positional):", result1)

# Calling using keyword arguments
result2 = simple_interest(principal=2000, rate=7, time=3)
print("Simple Interest (Keyword):", result2)


#5. Create a Student class with attributes: name, marks. 
#Add a method to calculate grade based on marks. 
#Create at least two objects and display their grades. 

# Answer
# Create Student class
class Student:
    
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    # Method to calculate grade
    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Fail"


# Create objects
student1 = Student("Payal", 85)
student2 = Student("Rahul", 45)

# Display grades
print(student1.name, "Grade:", student1.calculate_grade())
print(student2.name, "Grade:", student2.calculate_grade())


#6. Create a BankAccount class with private attributes for balance. Provide methods to deposit and withdraw money. Ensure balance cannot be accessed directly.

# Answer
# Create BankAccount class
class BankAccount:
    
    def __init__(self, balance):
        self.__balance = balance   # Private attribute
    
    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount!")
    
    # Method to withdraw money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance or invalid amount!")
    
    # Method to check balance (controlled access)
    def get_balance(self):
        return self.__balance


# Create object
account1 = BankAccount(1000)

# Perform operations
account1.deposit(500)
account1.withdraw(300)

print("Current Balance:", account1.get_balance())


#7. Write a program that takes two numbers from the user and performs division. 
#Handle the following exceptions: 
#• Division by zero 
#• Invalid input type

# Answer
# Program to handle division exceptions
try:
    # Input two numbers from the user
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    
    # Perform division
    result = num1 / num2
    print("Result:", result)
    
except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")
except ValueError:
    print("Error: Please enter valid numbers!")
finally:
    print("Program finished.")


#8. Create a custom exception that raises an error if a user enters age less than 0 or greater than 120.

# Answer
# Custom Exception Class
class InvalidAgeError(Exception):
    pass


try:
    age = int(input("Enter your age: "))
    
    # Check age condition
    if age < 0 or age > 120:
        raise InvalidAgeError("Age must be between 0 and 120.")
    
    print("Valid age entered:", age)

except InvalidAgeError as e:
    print("Custom Error:", e)

except ValueError:
    print("Error: Please enter a valid integer!")

finally:
    print("Program ended.")


#9. Write a program that: 
#• Creates a file 
#• Writes student data (name and marks) 
#• Reads and displays the content 

#Answer
# Create and write to file
file = open("students.txt", "w")

file.write("Name: Payal, Marks: 85\n")
file.write("Name: Rahul, Marks: 72\n")
file.write("Name: Anjali, Marks: 90\n")

file.close()


# Read and display file content
file = open("students.txt", "r")

content = file.read()
print("Student Data:\n")
print(content)

file.close()


#10. Write a program that reads numbers from a file and calculates: 
#• Total 
#• Average 
#Handle the case if the file does not exist. 

#Answer
try:
    with open("numbers.txt", "r") as file:
        numbers = []
        
        for line in file:
            numbers.append(float(line.strip()))
        
        total = sum(numbers)
        average = total / len(numbers)
        
        print("Total:", total)
        print("Average:", average)

except FileNotFoundError:
    print("Error: File does not exist!")

except ZeroDivisionError:
    print("Error: File is empty, cannot calculate average.")

