print ("=" * 50)
print ("Password Strength Checker")
print ("=" * 50)
print ("Check How Strong Your Password Is")
print ("=" * 50)

# User Input
name = input("Enter Your Name: ")
password = input("Enter Your Password: ")

# Create Boolean Variables
has_upper = False
has_lower = False
has_digit = False
has_special = False

# Check Password Characters
for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    elif not char.isalnum():
        has_special = True

# Password Strength Calculation
score = 0

if len(password) >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1

if score <= 2:
    strength = "Weak"
elif score == 3 or score == 4:
    strength = "Moderate"
else:
    strength = "Strong"

# Display Password Analysis Report
print ("=" * 50)
print ("Password Analysis Report")
print ("=" * 50)

print (f"Name: {name}")
print (f"Password: {len(password)} characters")
print (f"Contains Uppercase: {has_upper}")
print (f"Contains Lowercase: {has_lower}")
print (f"Contains Digit: {has_digit}")
print (f"Contains Special Character: {has_special}")

print ("=" * 50)
print (f"Password Score: {score}/5")
print (f"Password Strength: {strength}")
print ("=" * 50)