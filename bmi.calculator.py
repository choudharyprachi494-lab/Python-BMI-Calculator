

# BMI Calculator Project

print("================================")
print("       BMI CALCULATOR")
print("================================")

# Taking user input

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in metres: "))

# Calculate BMI

bmi = weight / (height ** 2)

print("Your BMI is:", round(bmi, 2))

# Displaying the entered information

print("Your weight is:", weight, "kg")
print("Your height is:", height, "metres")
