name = input("What is your name? ")
age = int(input("How old are you? "))  # Convert input to integer

# Calculate the age next year
next_year_age = age + 1

# Print a greeting and next year's age
print("Hello,", name)
print("Next year, you will be", next_year_age)

# Check if the user is a teenager
is_teen = age >= 13 and age <= 19
print("Are you a teenager?", is_teen)
