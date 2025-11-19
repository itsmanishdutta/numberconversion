print("=== Number Conversion Program ===")

# Taking integer input
n = int(input("Enter a number: "))

# Basic conversions
print("\n--- Basic Conversions ---")
print(f"Binary of {n}       : {bin(n)}")
print(f"Octal of {n}        : {oct(n)}")
print(f"Hexadecimal of {n}  : {hex(n)}")

# Ordinal (ASCII) of each digit
print("\n--- Ordinal of Each Digit ---")
for digit in str(n):
    print(f"Ordinal of '{digit}' : {ord(digit)}")

# Convert a character to its ASCII (ord)
print("\n--- Character to ASCII (ord) ---")
ch = input("Enter a single character: ")
if len(ch) == 1:
    print(f"ASCII of '{ch}' is {ord(ch)}")
else:
    print("Invalid input! Please enter only one character.")

# Convert ASCII number to character (chr)
print("\n--- ASCII to Character (chr) ---")
ascii_val = int(input("Enter an ASCII value (0-127): "))
if 0 <= ascii_val <= 127:
    print(f"Character of ASCII {ascii_val} is '{chr(ascii_val)}'")
else:
    print("Invalid ASCII number!")

# Display small ASCII chart
print("\n--- ASCII Table (A-Z and a-z) ---")
print("Uppercase Letters:")
for i in range(65, 91):
    print(f"{i} : {chr(i)}")

print("\nLowercase Letters:")
for i in range(97, 123):
    print(f"{i} : {chr(i)}")

print("\n=== Program Finished ===")
