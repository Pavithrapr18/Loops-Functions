import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

attempts = 3

while attempts > 0:
    guess = int(input("Guess the number (between 1 and 10): "))

    if guess < 1 or guess > 10:
        print("Your guess is out of range. Please guess a number between 1 and 10.")
        continue

    attempts -= 1

    if guess > secret_number:
        print("Too high. Try again.")

    elif guess < secret_number:
        print("Too low. Try again.")

    else:
        print("Congratulations! You guessed the correct number.")
        break

else:
    print("Better luck next time!")
    print("The correct number was:", secret_number)



    # Get input from the user
number = int(input("Enter the number for which you want the multiplication table: "))

# Generate multiplication table
for i in range(1, 11):
    result = number * i
    print(number, "x", i, "=", result)


# Define a function to calculate BMI
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

# Get input from the user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = calculate_bmi(weight, height)

# Display result
print("Your BMI is:", round(bmi, 2))
