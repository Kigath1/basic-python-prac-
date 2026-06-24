# password input by the user 
password = input("Enter your password: ")

# Step 2: Define special characters
special_chars = "!@#$%^&*()"

# Step 3: Check each criterion
length_ok = len(password) >= 8

# Check for uppercase letters
has_upper = False
for char in password:
    if char.isupper():
        has_upper = True
        break

# Check for numbers
has_number = False
number_count = 0
for char in password:
    if char.isdigit():
        has_number = True
        number_count += 1
# Check for special characters
has_special = False
special_count = 0
for char in password:
    if char in special_chars:
        has_special = True
        special_count += 1

# Step 4: Display feedback
print("\nPassword feedback:")
print("-" * 40)

# Length feedback
if length_ok:
    print(f"✅ Length is OK - {len(password)} characters")
else:
    print(f"❌ Length is NOT OK - Only {len(password)} characters (needs 8+)")

if has_upper:
    print("✅ Letter case is OK - has uppercase characters")
else:
    print("❌ Letter case is NOT OK - has no uppercase characters")

if has_number:
    print(f"✅ Presence of numbers is OK - has {number_count} number(s)")
else:
    print("❌ Presence of numbers is NOT OK - has no numbers")
# Special character feedback
if has_special:
    print(f"✅ Presence of special characters is OK - has {special_count} special character(s)")
else:
    print("❌ Presence of special characters is NOT OK - has no special characters")

# print("-" * 40)
if length_ok and has_upper and has_number and has_special:
    print("🎉 PASSWORD STRONG! All criteria met!")
else:
    print("⚠️  Password needs improvement. Please fix the issues above.")

