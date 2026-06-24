# Question 2: Password Validator (Simple Version)

def check_password(password):
    special = "!@#$%^&*()"
    # Check each requirement
    length_ok = len(password) >= 8
    # Check for uppercase
    has_upper = False
    for char in password:
        if char.isupper():
            has_upper = True
            break
    
    # Check for numbers and count them
    has_number = False
    number_count = 0
    for char in password:
        if char.isdigit():
            has_number = True
            number_count += 1
    
    # Check for special characters and count them
    has_special = False
    special_count = 0
    for char in password:
        if char in special:
            has_special = True
            special_count += 1
    
    # Call the function

    # Show feedback
    print("\nPassword feedback:")
    print("-" * 40)

    # Length check
    if length_ok:
        print("✅ Length is OK")
    else:
        print("❌ Length is NOT OK - Only", len(password), "characters")

    # Uppercase check
    if has_upper:
        print("✅ Letter case is OK - has uppercase")
    else:
        print("❌ Letter case is NOT OK - no uppercase")

    # Number check
    if has_number:
        print("✅ Presence of numbers is OK - has", number_count, "number(s)")
    else:
        print("❌ Presence of numbers is NOT OK - no numbers")

    # Special character check
    if has_special:
        print("✅ Presence of special characters is OK - has", special_count, "special character(s)")
    else:
        print("❌ Presence of special characters is NOT OK - no special characters")

    print("-" * 40)

    # Final verdict using nested if
    if length_ok:
        if has_upper:
            if has_number:
                if has_special:
                    print("\n🎉 PASSWORD IS STRONG!")
                else:
                    print("\n⚠️ Add a special character")
            else:
                print("\n⚠️ Add a number")
        else:
            print("\n⚠️ Add an uppercase letter")
    else:
        print("\n⚠️ Password too short")

    print("\nThank you!")

    # Return all the results
    return length_ok, has_upper, has_number, number_count, has_special, special_count,length_ok, has_upper, has_number, number_count, has_special, special_count 


# ========== MAIN PROGRAM ==========

print("=" * 50)
print("PASSWORD CHECKER")
print("=" * 50)
print("Password must have:")
print("  - At least 8 characters")
print("  - At least 1 uppercase letter")
print("  - At least 1 number")
print("  - At least 1 special character (!@#$%^&*())")
print("=" * 50)

# Get password
password = input("\nEnter your password: ")

check_password(password)