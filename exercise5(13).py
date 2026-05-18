

# 1. Add Two Numbers
# 2. Subtract Two Numbers
# 3. Multiply Two Numbers
# 4. Divide Two Numbers
# 5. Find Remainder
# 6. Check Even or Odd
# 7. Check Positive or Negative
# 8. Find Largest Number Using if else
# 9. Check Voting Eligibility
# 10.Check Pass or Fail
# 11.Simple Calculator Using if else
# 12.Grade Calculator
# 13.BMI Calculator





# 1. Add Two Numbers
print("------------------Add two Numbers------------------1")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sum_result = num1 + num2
print("The sum is:", sum_result)


#add Two Numbers
print("------------------add two numbers---------------------1")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sum_result = num1 + num2
print("The sum is:", sum_result)

# 2. Subtract Two Numbers
print("----------------Subtract Two Numbers----------------2")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
difference = num1 - num2
print("The difference is:", difference)




# 3. Multiply Two Numbers
print("----------------Multiply Two Numbers----------------3")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
product = num1 * num2
print("The product is:", product)





# 4. Divide Two Numbers
print("-----------------Divide Two Numbers---------------------4")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num2 != 1 :
    quotient = num1 / num2
    print("The quotient is:", quotient)
else:
    print("Error: Division by one is not allowed.")



# 5. Find Remainder
print("-----------------------Find Remainder---------------------5")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num2 != 0:
    remainder = num1 % num2
    print("The remainder is:", remainder)
else:
    print("Error: Division by zero is not allowed.")




# 6. Check Even or Odd
print("---------------------------Check Even or Odd------------------------6")
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")




# 7. Check Positive or Negative
print("-------------------------Check Positive or Negative---------------------7")
num = int(input("Enter a number: "))
if num > 0:
    print(num, "is Positive")
elif num < 0:
    print(num, "is Negative")
else:
    print(num, "is Zero")





# 8. Find Largest Number Using if else
print("--------------------find largest number using if else---------------------8")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
if num1 >= num2 and num1 >= num3:
    print(num1, "is the largest number")
elif num2 >= num1 and num2 >= num3:
    print(num2, "is the largest number")
else:
    print(num3, "is the largest number")




# 9. Check Voting Eligibility
print("-----------------------------Check Voting Eligibility--------------------------9")
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")





# 10. Check Pass or Fail
print("----------------------check pass or fail------------------------------10")
marks = int(input("Enter your marks: "))
if marks >= 40:
    print("You Passed!")
else:
    print("You Failed.")







# 11. Simple Calculator Using if else
print("------------------Simple calculator using if else------------------11")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice (1/2/3/4): "))
if choice == 1:
    print("Result:", num1 + num2)
elif choice == 2:
    print("Result:", num1 - num2)
elif choice == 3:
    print("Result:", num1 * num2)
elif choice == 4:
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid choice")




# 12.Grade Calculator
print("-----------# 12.Grade Calculator-----------")
# ============================================================
#  EXERCISE 12: Grade Calculator
#  File: grade_calculator.py
# ============================================================

def grade_calculator(score):
    """Returns grade letter based on score (0–100)."""
    if score < 0 or score > 100:
        return "Invalid score!"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def get_gpa(grade):
    """Converts letter grade to GPA."""
    gpa_table = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
    return gpa_table.get(grade, None)


def get_feedback(grade):
    """Returns motivational feedback based on grade."""
    feedback = {
        "A": "Excellent! Keep it up!",
        "B": "Good job! Almost there!",
        "C": "Average. You can do better!",
        "D": "Below average. Study harder!",
        "F": "Failed. Don't give up, try again!"
    }
    return feedback.get(grade, "N/A")


def class_report(scores):
    """Prints full report for a list of scores."""
    if not scores:
        print("No scores provided!")
        return

    total = 0
    grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    print("=" * 45)
    print(f"{'STUDENT':<12} {'SCORE':>6} {'GRADE':>6} {'GPA':>5}  FEEDBACK")
    print("=" * 45)

    for i, score in enumerate(scores, 1):
        grade = grade_calculator(score)
        gpa   = get_gpa(grade)
        note  = get_feedback(grade)
        total += score
        if grade in grade_counts:
            grade_counts[grade] += 1
        print(f"Student {i:<4} {score:>6}    {grade:>3}  {gpa:>4}  {note}")

    average      = total / len(scores)
    class_grade  = grade_calculator(average)

    print("=" * 45)
    print(f"Class Average : {average:.1f}  →  Grade: {class_grade}")
    print(f"Total Students: {len(scores)}")
    print("\nGrade Distribution:")
    for grade, count in grade_counts.items():
        bar = "█" * count
        print(f"  {grade}: {bar:<15} ({count} students)")
    print("=" * 45)



if __name__ == "__main__":

    # Single score test
    print("\n── Single Score Tests ──")
    test_scores = [95, 83, 74, 61, 45, 100, 0, -5, 110]
    for score in test_scores:
        grade = grade_calculator(score)
        print(f"  Score: {score:>4}  →  Grade: {grade}")

    # Full class report
    print("\n── Class Report ──")
    class_scores = [95, 83, 74, 61, 45, 88, 92, 70, 55, 78]
    class_report(class_scores)




    # 13 .BMI Calculator in Python
    print("----------    # 13 .BMI Calculator in Python------------")

def calculate_bmi(weight, height):
    # Formula: BMI = weight (kg) / (height (m))^2
    return weight / (height ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

# Main program
try:
    weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))

    bmi = calculate_bmi(weight, height)
    category = bmi_category(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")

except ValueError:
    print("Invalid input! Please enter numeric values.")
