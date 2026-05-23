# Program to check if a number is a power of 8 or not

def is_power_of_8_method1(num):
    """
    Method 1: Using division approach
    Keep dividing the number by 8 until we get 1 or a non-integer
    """
    if num <= 0:
        return False
    
    while num % 8 == 0:
        num = num // 8
    
    return num == 1


def is_power_of_8_method2(num):
    """
    Method 2: Using logarithm
    If num is power of 8, then log8(num) should be an integer
    """
    if num <= 0:
        return False
    
    import math
    
    result = math.log(num) / math.log(8)
    
    # Check if result is close to an integer
    return abs(result - round(result)) < 1e-10


def is_power_of_8_method3(num):
    """
    Method 3: Using bit manipulation
    Powers of 8 have specific binary patterns
    8 = 2^3, so power of 8 = 2^(3k)
    """
    if num <= 0:
        return False
    
    # Check if num is a power of 2 first
    if (num & (num - 1)) != 0:
        return False
    
    # Count trailing zeros in binary
    # For power of 8, trailing zeros should be multiple of 3
    count = 0
    temp = num
    
    while (temp & 1) == 0:
        count += 1
        temp = temp >> 1
    
    return count % 3 == 0


def get_power_of_8(num):
    """
    If num is power of 8, return the exponent
    8^x = num, find x
    """
    if not is_power_of_8_method1(num):
        return -1
    
    power = 0
    temp = num
    
    while temp != 1:
        temp = temp // 8
        power += 1
    
    return power


# Main program
print("="*60)
print("CHECK IF A NUMBER IS A POWER OF 8")
print("="*60)

# Get input from user
number = int(input("\nEnter a number: "))

# Check using all methods
result1 = is_power_of_8_method1(number)
result2 = is_power_of_8_method2(number)
result3 = is_power_of_8_method3(number)

# Display results
print(f"\nNumber: {number}")
print(f"Binary representation: {bin(number) if number > 0 else 'N/A'}")

if number > 0:
    print(f"\nMethod 1 (Division): {result1}")
    print(f"Method 2 (Logarithm): {result2}")
    print(f"Method 3 (Bit Manipulation): {result3}")
    
    if result1:
        power = get_power_of_8(number)
        print(f"\n✓ YES, {number} is a power of 8")
        print(f"  8^{power} = {number}")
    else:
        print(f"\n✗ NO, {number} is NOT a power of 8")
else:
    print("\n✗ Please enter a positive number!")


# Show powers of 8
print("\n" + "="*60)
print("POWERS OF 8 REFERENCE")
print("="*60)

print("\nFirst 10 powers of 8:")
for i in range(10):
    value = 8 ** i
    binary = bin(value)[2:]
    print(f"8^{i} = {value:>15} (Binary: {binary})")


# Example demonstrations
print("\n" + "="*60)
print("EXAMPLE DEMONSTRATIONS")
print("="*60)

test_numbers = [1, 8, 16, 64, 128, 256, 512, 1024, 4096, 32768, 
                100, 200, 256, 512, 1000, 2048]

print("\nTesting various numbers:")
print("-" * 60)

for num in test_numbers:
    result = is_power_of_8_method1(num)
    
    if result:
        power = get_power_of_8(num)
        binary = bin(num)[2:]
        print(f"{num:>6} ✓ YES  (8^{power}, Binary: {binary})")
    else:
        binary = bin(num)[2:]
        print(f"{num:>6} ✗ NO   (Binary: {binary})")


# Interactive mode
print("\n" + "="*60)
print("INTERACTIVE MODE")
print("="*60)

while True:
    user_input = input("\nEnter a number (or 'q' to quit): ")
    
    if user_input.lower() == 'q':
        print("Goodbye!")
        break
    
    try:
        num = int(user_input)
        
        if num <= 0:
            print("Please enter a positive number!")
            continue
        
        result = is_power_of_8_method1(num)
        binary = bin(num)[2:]
        
        print(f"Number: {num}")
        print(f"Binary: {binary}")
        
        if result:
            power = get_power_of_8(num)
            print(f"✓ YES, {num} is a power of 8")
            print(f"  8^{power} = {num}")
        else:
            print(f"✗ NO, {num} is NOT a power of 8")
            
    except ValueError:
        print("Please enter a valid number!")


# Detailed analysis function
print("\n" + "="*60)
print("DETAILED ANALYSIS")
print("="*60)

def detailed_analysis(num):
    """
    Provides detailed analysis of why a number is or isn't a power of 8
    """
    if num <= 0:
        print("Enter a positive number!")
        return
    
    print(f"\nAnalyzing number: {num}")
    print(f"Binary: {bin(num)[2:]}")
    
    # Check if power of 2
    is_power_of_2 = (num & (num - 1)) == 0 and num != 0
    print(f"Is power of 2: {is_power_of_2}")
    
    if is_power_of_2:
        # Count trailing zeros
        trailing_zeros = (num & -num).bit_length() - 1
        print(f"Trailing zeros in binary: {trailing_zeros}")
        print(f"Is trailing zeros divisible by 3: {trailing_zeros % 3 == 0}")
        
        is_power_of_8 = trailing_zeros % 3 == 0
        
        if is_power_of_8:
            power = get_power_of_8(num)
            print(f"\n✓ {num} is a power of 8")
            print(f"  8^{power} = {num}")
        else:
            print(f"\n✗ {num} is a power of 2, but NOT a power of 8")
    else:
        print(f"\n✗ {num} is NOT even a power of 2, so it can't be a power of 8")


# Run detailed analysis on examples
test_numbers_analysis = [64, 128, 512, 1024]

for num in test_numbers_analysis:
    detailed_analysis(num)