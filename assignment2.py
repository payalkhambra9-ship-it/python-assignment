#Question 1:Write a user-defined function that takes a number as input and returns:
#*"Positive Even"
#*"Positive Odd"
#*"Negative"
#*"Zero"
#Use proper conditional statements and explain your logic.

#Answer
#Program Code (Python):
def check_number(num):
    if num == 0:
        return "Zero"
    elif num > 0:
        if num % 2 == 0:
            return "Positive Even"
        else:
            return "Positive Odd"
    else:
        return "Negative"

#Explanation of Logic:
#The function check_number() accepts one parameter num.
#The first condition checks whether the number is equal to 0.
#If true, the function returns "Zero".
#If the number is greater than 0, it is a positive number.
#The modulo operator % is used to check even or odd:
#If num % 2 == 0, the number is Positive Even.
#Otherwise, the number is Positive Odd.
#If none of the above conditions are satisfied, the number must be less than 0, so the function returns "Negative".

#Question 2:Write a function that accepts three numbers and returns the largest number without using built-in functions like max().
#Explain how your conditional structure ensures correctness.

#Answer:
#Program Code (Python):
def find_largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
    
# Explanation of Logic:
#1.The function find_largest() takes three numbers a, b, and c as input.
#2.The first if condition checks whether a is greater than or equal to both b and c.
    #*If this condition is true, a is the largest number and is returned.
#3.The elif condition checks whether b is greater than or equal to both a and c.
    #*If true, b is the largest number and is returned.
#4.If neither of the above conditions is satisfied, the else block executes.
    #*This means c is greater than or equal to both a and b, so c is returned.

#How the Conditional Structure Ensures Correctness:
#*The conditions use relational operators (>=) to compare all three numbers.
#*Each number is compared with the other two, ensuring that the returned value is greater than or equal to the remaining numbers.
#*Using >= also correctly handles cases where two or more numbers are equal.
#*The if-elif-else structure guarantees that exactly one condition is true, so the function always returns the correct largest number.

#Question 3:Write a function that accepts a student’s marks and returns the grade based on the following logic:
#90+ → A
#75–89 → B
#50–74 → C
#Below 50 → Fail
#Use nested conditional statements and justify your approach

#Answer:
#Program Code (Python):
def calculate_grade(marks):
    if marks >= 50:
        if marks >= 75:
            if marks >= 90:
                return "A"
            else:
                return "B"
        else:
            return "C"
    else:
        return "Fail"

#Explanation of Logic:
#1.The function calculate_grade() takes one argument marks.
#2.The outer if condition checks whether the marks are 50 or above:
   #*If not, the student has failed, and the function returns "Fail" 😞
#3.If marks are 50 or more, nested conditions are used:
   #*If marks are 75 or more, we check further:
   #*If marks are 90 or more, the grade is "A" 🙂
   #*Otherwise, the grade is "B"
   #*If marks are between 50 and 74, the grade is "C"

#Justification of Approach:
#*Nested conditional statements are used to reflect the hierarchical grading structure.
#*Higher grade conditions are checked first to avoid incorrect classification.
#*This structure ensures accurate decision-making for every possible range of marks.
#*The logic is clear, readable, and easy to modify if grading rules change in the future

#Question 4:Write a function that takes age as input.
#If age is negative, raise an error.
   #*If age is below 18, return "Minor", otherwise return "Adult".
   #*Explain how conditional statements help in input validation.

#Answer:
#Program Code (Python):
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age < 18:
        return "Minor"
    else:
        return "Adult"

#Explanation of Logic:
#1.The function check_age() takes one parameter age.
#2.The first if condition checks whether the age is negative:
     #*A negative age is invalid, so the function raises an error using ValueError.
#3.The elif condition checks whether the age is less than 18:
     #*If true, the function returns "Minor".
#4.If none of the above conditions are satisfied:
     #*The age must be 18 or above, so the function returns "Adult"

#How Conditional Statements Help in Input Validation:
#*Conditional statements allow the program to check invalid inputs before processing.
#*The if age < 0 condition prevents incorrect or meaningless values from being used.
#*By raising an error, the program stops execution and informs the user about the mistake.
#*This ensures that only valid and meaningful data is processed, making the program more reliable and secure.

#Question 5:Write a function that accepts a list of integers and:
#*Counts even numbers
#*Ignores negative numbers
#*Stops processing if zero appears
#*Use both loops and conditional statements inside the function.

#Answer:
#Program Code (Python):
def count_even_numbers(numbers):
    count = 0
    for num in numbers:
        if num == 0:
            break
        elif num < 0:
            continue
        elif num % 2 == 0:
            count += 1
    return count

#Explanation of Logic:
#1.The function count_even_numbers() takes a list of integers as input.
#2.A variable count is initialized to store the number of even integers.
#3.A for loop is used to iterate through each element in the list.
#4.Inside the loop:
     #*If the number is 0, the break statement stops further processing of the list.
     #*If the number is negative, the continue statement skips it and moves to the next element.
     #*If the number is even (num % 2 == 0), the counter is increased by 1.
#5.After the loop ends, the function returns the total count of even numbers.

#How Loops and Conditional Statements Are Used:
#1.The loop allows the function to process multiple values in the list.
#2.Conditional statements check each number and decide whether to:
     #*Stop execution (break)
     #*Ignore a value (continue)
     #*Count the number as even
#3.This combination ensures correct logic flow and efficient processing.