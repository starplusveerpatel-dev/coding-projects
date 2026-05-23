# Program to convert Binary to Decimal

def binary_to_decimal_method1(binary_str):
    """
    Method 1: Using built-in int() function with base 2
    """
    try:
        decimal = int(binary_str, 2)
        return decimal
    except ValueError:
        return None


def binary_to_decimal_method2(binary_str):
    """
    Method 2: Manual conversion using positional notation
    Each bit position represents a power of 2
    """
    decimal = 0
    power = 0
    
    # Process binary string from right to left
    for bit in reversed(binary_str):
        if bit == '1':
            decimal += 2 ** power
        elif bit != '0':
            return None  # Invalid binary digit
        power += 1
    
    return decimal


def binary_to_decimal_method3(binary_str):
    """
    Method 3: Using bit shifting
    Left shift each bit and add to result
    """
    decimal = 0
    
    for bit in binary_str:
        if bit not in ['0', '1']:
            return None
        
        decimal = decimal << 1  # Left shift by 1 (multiply by 2)
        decimal += int(bit)
    
    return decimal


def binary_to_decimal_with_steps(binary_str):
    """
    Method 4: Convert with detailed steps shown
    """
    if not all(c in '01' for c in binary_str):
        return None, None
    
    steps = []
    decimal = 0
    
    # Process from right to left
    for i, bit in enumerate(reversed(binary_str)):
        power = i
        value = int(bit) * (2 ** power)
        decimal += value
        
        if bit == '1':
            steps.append(f"Position {power}: {bit} × 2^{power} = {value}")
    
    return decimal, steps


def is_valid_binary(binary_str):
    """
    Check if string is valid binary number
    """
    if not binary_str:
        return False
    
    # Remove spaces
    binary_str = binary_str.replace(' ', '')
    
    # Check if all characters are 0 or 1
    return all(c in '01' for c in binary_str)


def decimal_to_binary(decimal):
    """
    Convert decimal to binary (reverse operation)
    """
    if decimal == 0:
        return '0'
    
    binary = ''
    num = decimal
    
    while num > 0:
        binary = str(num % 2) + binary
        num = num // 2
    
    return binary


def binary_with_prefix_to_decimal(binary_str):
    """
    Handle binary with '0b' prefix
    """
    binary_str = binary_str.strip()
    
    # Remove '0b' prefix if present
    if binary_str.startswith('0b') or binary_str.startswith('0B'):
        binary_str = binary_str[2:]
    
    return binary_to_decimal_method1(binary_str)


def get_bit_positions(binary_str):
    """
    Get positions of all '1' bits in binary number
    """
    positions = []
    
    for i, bit in enumerate(reversed(binary_str)):
        if bit == '1':
            positions.append(i)
    
    return positions


def count_bits(binary_str):
    """
    Count total bits and number of 1s and 0s
    """
    binary_str = binary_str.replace(' ', '')
    
    total_bits = len(binary_str)
    ones = binary_str.count('1')
    zeros = binary_str.count('0')
    
    return {
        'total': total_bits,
        'ones': ones,
        'zeros': zeros
    }


# Main program
print("="*70)
print("BINARY TO DECIMAL CONVERTER")
print("="*70)

# Menu
while True:
    print("\n" + "="*70)
    print("MENU")
    print("="*70)
    print("\n1. Convert single binary number to decimal")
    print("2. Convert multiple binary numbers")
    print("3. Show conversion steps in detail")
    print("4. Analyze binary number")
    print("5. Compare conversion methods")
    print("6. Binary and Decimal comparison table")
    print("7. Convert with 0b prefix")
    print("8. Exit")
    
    choice = input("\nEnter your choice (1-8): ")
    
    # Option 1: Single conversion
    if choice == "1":
        print("\n" + "="*70)
        print("CONVERT BINARY TO DECIMAL")
        print("="*70)
        
        binary_input = input("\nEnter binary number: ").strip()
        
        if not is_valid_binary(binary_input):
            print("Invalid binary number! Use only 0 and 1.")
            continue
        
        binary_input = binary_input.replace(' ', '')
        decimal = binary_to_decimal_method1(binary_input)
        
        print(f"\n--- Results ---")
        print(f"Binary: {binary_input}")
        print(f"Decimal: {decimal}")
        
        # Show reverse conversion
        binary_check = decimal_to_binary(decimal)
        print(f"Verification (Decimal to Binary): {binary_check}")
        print(f"Match: {binary_check == binary_input}")
    
    # Option 2: Multiple conversions
    elif choice == "2":
        print("\n" + "="*70)
        print("CONVERT MULTIPLE BINARY NUMBERS")
        print("="*70)
        
        print("\nEnter binary numbers separated by space (or comma):")
        user_input = input().replace(',', ' ')
        
        binary_numbers = [b.strip() for b in user_input.split()]
        
        print(f"\n--- Results ---")
        print(f"{'Binary':<20} {'Decimal':<15} {'Valid':<10}")
        print("-" * 70)
        
        for binary in binary_numbers:
            if is_valid_binary(binary):
                binary = binary.replace(' ', '')
                decimal = binary_to_decimal_method1(binary)
                print(f"{binary:<20} {decimal:<15} ✓")
            else:
                print(f"{binary:<20} {'N/A':<15} ✗")
    
    # Option 3: Detailed steps
    elif choice == "3":
        print("\n" + "="*70)
        print("CONVERSION WITH DETAILED STEPS")
        print("="*70)
        
        binary_input = input("\nEnter binary number: ").strip().replace(' ', '')
        
        if not is_valid_binary(binary_input):
            print("Invalid binary number!")
            continue
        
        decimal, steps = binary_to_decimal_with_steps(binary_input)
        
        print(f"\n--- Conversion Process ---")
        print(f"Binary: {binary_input}")
        print(f"\nStep-by-step breakdown:")
        print(f"Position (from right): 0, 1, 2, 3, ...")
        print(f"Power of 2:            2^0, 2^1, 2^2, 2^3, ...")
        print(f"Binary number:         {' '.join(reversed(binary_input))}")
        
        print(f"\nCalculations:")
        for step in reversed(steps):
            print(f"  {step}")
        
        print(f"\nSum of all contributions:")
        sum_str = " + ".join([str(int(b) * (2 ** i)) 
                              for i, b in enumerate(reversed(binary_input)) if b == '1'])
        print(f"  {sum_str}")
        
        print(f"\n--- Result ---")
        print(f"Decimal: {decimal}")
    
    # Option 4: Analyze binary number
    elif choice == "4":
        print("\n" + "="*70)
        print("ANALYZE BINARY NUMBER")
        print("="*70)
        
        binary_input = input("\nEnter binary number: ").strip().replace(' ', '')
        
        if not is_valid_binary(binary_input):
            print("Invalid binary number!")
            continue
        
        decimal = binary_to_decimal_method1(binary_input)
        bit_counts = count_bits(binary_input)
        bit_positions = get_bit_positions(binary_input)
        
        print(f"\n--- Analysis ---")
        print(f"Binary: {binary_input}")
        print(f"Decimal: {decimal}")
        
        print(f"\nBit Information:")
        print(f"  Total bits: {bit_counts['total']}")
        print(f"  Number of 1s: {bit_counts['ones']}")
        print(f"  Number of 0s: {bit_counts['zeros']}")
        
        print(f"\nPositions of 1s (0-indexed from right): {bit_positions}")
        
        # Check if power of 2
        if decimal > 0 and (decimal & (decimal - 1)) == 0:
            import math
            power = int(math.log2(decimal))
            print(f"This is a power of 2: 2^{power}")
        
        # Check if all 1s
        if all(b == '1' for b in binary_input):
            print(f"All bits are 1: This is 2^{len(binary_input)} - 1")
        
        # Highest set bit
        if bit_positions:
            highest_bit = max(bit_positions)
            print(f"Highest set bit position: {highest_bit}")
            print(f"Value: 2^{highest_bit} = {2**highest_bit}")
    
    # Option 5: Compare methods
    elif choice == "5":
        print("\n" + "="*70)
        print("COMPARE CONVERSION METHODS")
        print("="*70)
        
        binary_input = input("\nEnter binary number: ").strip().replace(' ', '')
        
        if not is_valid_binary(binary_input):
            print("Invalid binary number!")
            continue
        
        print(f"\n--- Results from Different Methods ---")
        
        result1 = binary_to_decimal_method1(binary_input)
        result2 = binary_to_decimal_method2(binary_input)
        result3 = binary_to_decimal_method3(binary_input)
        
        print(f"Method 1 (Built-in int()): {result1}")
        print(f"Method 2 (Power of 2): {result2}")
        print(f"Method 3 (Bit shifting): {result3}")
        
        print(f"\nAll methods match: {result1 == result2 == result3}")
    
    # Option 6: Comparison table
    elif choice == "6":
        print("\n" + "="*70)
        print("BINARY TO DECIMAL REFERENCE TABLE")
        print("="*70)
        
        print(f"\n{'Binary':<15} {'Decimal':<10} {'Hex':<8} {'Description':<20}")
        print("-" * 70)
        
        for i in range(16):
            binary = bin(i)[2:]
            hexadecimal = hex(i)[2:].upper()
            description = ""
            
            if i == 0:
                description = "Zero"
            elif i == 1:
                description = "One/True"
            elif i & (i - 1) == 0:
                description = f"Power of 2 (2^{i.bit_length()-1})"
            elif all(b == '1' for b in binary):
                description = f"All 1s (2^{len(binary)}-1)"
            
            print(f"{binary:<15} {i:<10} {hexadecimal:<8} {description:<20}")
        
        print("\n" + "-"*70)
        print("Extended range (16-32):")
        print("-" * 70)
        
        print(f"{'Binary':<20} {'Decimal':<10} {'Hex':<8}")
        print("-" * 70)
        
        for i in [16, 32, 64, 128, 256, 512, 1024]:
            binary = bin(i)[2:]
            hexadecimal = hex(i)[2:].upper()
            print(f"{binary:<20} {i:<10} {hexadecimal:<8}")
    
    # Option 7: Convert with 0b prefix
    elif choice == "7":
        print("\n" + "="*70)
        print("CONVERT BINARY WITH 0b PREFIX")
        print("="*70)
        
        binary_input = input("\nEnter binary number (with or without 0b prefix): ")
        
        decimal = binary_with_prefix_to_decimal(binary_input)
        
        if decimal is not None:
            print(f"\n--- Results ---")
            print(f"Input: {binary_input}")
            print(f"Decimal: {decimal}")
            print(f"Hex: {hex(decimal)}")
            print(f"Octal: {oct(decimal)}")
        else:
            print("Invalid binary number!")
    
    # Option 8: Exit
    elif choice == "8":
        print("\nThank you for using Binary to Decimal Converter!")
        break
    
    else:
        print("\nInvalid choice! Please try again.")


# Example demonstrations
print("\n" + "="*70)
print("EXAMPLE PROBLEMS")
print("="*70)

# Example 1
print("\n1. SIMPLE EXAMPLE: Convert 1010 to decimal")
print("-" * 70)

binary = "1010"
decimal = binary_to_decimal_method1(binary)

print(f"Binary: {binary}")
print(f"Calculation: 1×2³ + 0×2² + 1×2¹ + 0×2⁰")
print(f"           = 1×8 + 0×4 + 1×2 + 0×1")
print(f"           = 8 + 0 + 2 + 0")
print(f"           = {decimal}")

# Example 2
print("\n2. EXAMPLE: Convert 11111111 to decimal")
print("-" * 70)

binary = "11111111"
decimal = binary_to_decimal_method1(binary)

print(f"Binary: {binary}")
print(f"This is all 1s, so it equals 2^8 - 1")
print(f"Decimal: {decimal}")

# Example 3
print("\n3. EXAMPLE: Convert 10000000 to decimal")
print("-" * 70)

binary = "10000000"
decimal = binary_to_decimal_method1(binary)

print(f"Binary: {binary}")
print(f"This is a single 1 followed by zeros (power of 2)")
print(f"Decimal: {decimal} = 2^7")

# Example 4
print("\n4. EXAMPLE: Convert 11010110 to decimal")
print("-" * 70)

binary = "11010110"
decimal, steps = binary_to_decimal_with_steps(binary)

print(f"Binary: {binary}")
print(f"\nDetailed calculation:")

for step in reversed(steps):
    print(f"  {step}")

print(f"\nSum: 128 + 64 + 16 + 4 + 2 = {decimal}")

# Example 5
print("\n5. COMPARISON: Different binary numbers")
print("-" * 70)

binaries = ["0", "1", "10", "11", "100", "101", "110", "111", "1000"]

print(f"{'Binary':<10} {'Decimal':<10} {'Bits':<10} {'Notes':<20}")
print("-" * 70)

for binary in binaries:
    decimal = binary_to_decimal_method1(binary)
    bit_info = count_bits(binary)
    
    notes = ""
    if decimal > 0 and (decimal & (decimal - 1)) == 0:
        notes = f"2^{len(binary)-1}"
    
    print(f"{binary:<10} {decimal:<10} {bit_info['total']:<10} {notes:<20}")


# Power of 2 demonstration
print("\n" + "="*70)
print("POWERS OF 2 IN BINARY")
print("="*70)

print(f"\n{'Power':<10} {'Binary':<20} {'Decimal':<10}")
print("-" * 70)

for power in range(10):
    decimal = 2 ** power
    binary = bin(decimal)[2:]
    print(f"2^{power:<8} {binary:<20} {decimal:<10}")


# Conversion shortcuts
print("\n" + "="*70)
print("CONVERSION SHORTCUTS")
print("="*70)

print("\nQuick patterns to remember:")
print("-" * 70)

print("\n1. All 1s pattern:")
print("   Binary 1 = Decimal 1 = 2^1 - 1")
print("   Binary 11 = Decimal 3 = 2^2 - 1")
print("   Binary 111 = Decimal 7 = 2^3 - 1")
print("   Binary 1111 = Decimal 15 = 2^4 - 1")

print("\n2. Single 1 (Power of 2):")
print("   Binary 1 = Decimal 1 = 2^0")
print("   Binary 10 = Decimal 2 = 2^1")
print("   Binary 100 = Decimal 4 = 2^2")
print("   Binary 1000 = Decimal 8 = 2^3")

print("\n3. Doubling pattern:")
print("   Each new bit on left doubles the value")
print("   0 → 1 (×2)")
print("   01 → 10 (×2)")
print("   010 → 100 (×2)")