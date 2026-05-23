# Program to reverse all bits of a number and form a new number

def reverse_bits_method1(num, bit_length=None):
    """
    Method 1: Using string manipulation
    Convert to binary, reverse string, convert back to decimal
    """
    if num < 0:
        return None
    
    # Convert to binary (without '0b' prefix)
    binary = bin(num)[2:]
    
    # If bit_length is specified, pad with zeros
    if bit_length:
        binary = binary.zfill(bit_length)
    
    # Reverse the binary string
    reversed_binary = binary[::-1]
    
    # Convert back to decimal
    reversed_num = int(reversed_binary, 2)
    
    return reversed_num, binary, reversed_binary


def reverse_bits_method2(num):
    """
    Method 2: Using bit manipulation
    Extract bits from right and build result from left
    """
    if num < 0:
        return None
    
    reversed_num = 0
    
    while num > 0:
        # Extract rightmost bit
        bit = num & 1
        
        # Shift reversed_num left and add the bit
        reversed_num = (reversed_num << 1) | bit
        
        # Shift num right
        num = num >> 1
    
    return reversed_num


def reverse_bits_fixed_length(num, bit_length=32):
    """
    Method 3: Reverse bits within a fixed length (32-bit or 64-bit)
    Useful for systems with fixed-width integers
    """
    if num < 0:
        return None
    
    reversed_num = 0
    
    for i in range(bit_length):
        # Extract bit at position i from right
        bit = (num >> i) & 1
        
        # Place it at position (bit_length - 1 - i)
        reversed_num |= (bit << (bit_length - 1 - i))
    
    return reversed_num


def reverse_bits_with_leading_zeros(num, total_bits):
    """
    Method 4: Reverse bits and maintain leading zeros
    Pads binary representation to specified total bits
    """
    if num < 0:
        return None
    
    binary = bin(num)[2:].zfill(total_bits)
    reversed_binary = binary[::-1]
    reversed_num = int(reversed_binary, 2)
    
    return reversed_num, binary, reversed_binary


# Main program
print("="*70)
print("REVERSE ALL BITS OF A NUMBER")
print("="*70)

# Get input from user
number = int(input("\nEnter a number: "))

if number < 0:
    print("Please enter a non-negative number!")
else:
    # Method 1: String manipulation
    result1, original_binary, reversed_binary = reverse_bits_method1(number)
    
    # Method 2: Bit manipulation
    result2 = reverse_bits_method2(number)
    
    # Display results
    print(f"\nOriginal number: {number}")
    print(f"Original binary: {original_binary}")
    print(f"Reversed binary: {reversed_binary}")
    print(f"Reversed number: {result1}")
    
    print(f"\nVerification (Method 2): {result2}")
    print(f"Both methods match: {result1 == result2}")
    
    # Fixed length reversal (32-bit)
    result_32bit = reverse_bits_fixed_length(number, 32)
    print(f"\n32-bit fixed length reversed: {result_32bit}")
    print(f"Binary (32-bit): {bin(result_32bit)[2:].zfill(32)}")


# Example demonstrations
print("\n" + "="*70)
print("EXAMPLE DEMONSTRATIONS")
print("="*70)

test_numbers = [1, 2, 3, 5, 8, 12, 15, 16, 32, 64, 100, 255, 256, 1024]

print("\nReversing bits of various numbers:")
print("-" * 70)
print(f"{'Number':<10} {'Binary':<20} {'Reversed Bin':<20} {'Reversed Num':<10}")
print("-" * 70)

for num in test_numbers:
    reversed_num, binary, rev_binary = reverse_bits_method1(num)
    print(f"{num:<10} {binary:<20} {rev_binary:<20} {reversed_num:<10}")


# Detailed analysis
print("\n" + "="*70)
print("DETAILED ANALYSIS")
print("="*70)

def detailed_analysis(num):
    """
    Provides detailed step-by-step analysis of bit reversal
    """
    print(f"\nAnalyzing number: {num}")
    print(f"Original binary: {bin(num)[2:]}")
    
    binary_str = bin(num)[2:]
    
    print(f"\nStep-by-step reversal:")
    print(f"Original bits (left to right): {' '.join(binary_str)}")
    print(f"Reversed bits (left to right): {' '.join(binary_str[::-1])}")
    
    reversed_num, _, reversed_binary = reverse_bits_method1(num)
    
    print(f"\nOriginal:   {binary_str:>20}")
    print(f"Reversed:   {reversed_binary:>20}")
    print(f"\nOriginal number: {num}")
    print(f"Reversed number: {reversed_num}")


# Run detailed analysis
for num in [5, 12, 15, 256]:
    detailed_analysis(num)


# Interactive mode
print("\n" + "="*70)
print("INTERACTIVE MODE")
print("="*70)

while True:
    user_input = input("\nEnter a number (or 'q' to quit): ")
    
    if user_input.lower() == 'q':
        print("Goodbye!")
        break
    
    try:
        num = int(user_input)
        
        if num < 0:
            print("Please enter a non-negative number!")
            continue
        
        reversed_num, binary, rev_binary = reverse_bits_method1(num)
        
        print(f"\nOriginal number: {num}")
        print(f"Original binary: {binary}")
        print(f"Reversed binary: {rev_binary}")
        print(f"Reversed number: {reversed_num}")
        
        # Also show 32-bit version
        reversed_32 = reverse_bits_fixed_length(num, 32)
        print(f"\n32-bit reversed: {reversed_32}")
        print(f"32-bit binary:   {bin(reversed_32)[2:].zfill(32)}")
        
    except ValueError:
        print("Please enter a valid number!")


# Pattern demonstration
print("\n" + "="*70)
print("BIT REVERSAL PATTERNS")
print("="*70)

print("\nPowers of 2 and their reversals:")
print("-" * 70)

for power in range(10):
    num = 2 ** power
    binary = bin(num)[2:]
    reversed_num, _, reversed_binary = reverse_bits_method1(num)
    
    print(f"2^{power:<2} = {num:<6} | Binary: {binary:<15} | "
          f"Reversed: {reversed_binary:<15} | Result: {reversed_num}")


# Comparison of methods
print("\n" + "="*70)
print("COMPARISON OF REVERSAL METHODS")
print("="*70)

test_num = 123

print(f"\nReversal of {test_num}:")
print("-" * 70)

# Method 1
result1, binary, rev_binary = reverse_bits_method1(test_num)
print(f"Method 1 (String): {result1}")

# Method 2
result2 = reverse_bits_method2(test_num)
print(f"Method 2 (Bit Manipulation): {result2}")

# Method 3 (32-bit)
result3 = reverse_bits_fixed_length(test_num, 32)
print(f"Method 3 (32-bit Fixed): {result3}")

# Method 3 (64-bit)
result4 = reverse_bits_fixed_length(test_num, 64)
print(f"Method 4 (64-bit Fixed): {result4}")

print(f"\nAll variable-length methods match: {result1 == result2}")
print(f"32-bit and 64-bit differ: {result3 != result4}")


# Double reversal test
print("\n" + "="*70)
print("DOUBLE REVERSAL TEST")
print("="*70)

print("\nDouble reversing should return to original (for variable-length):")
print("-" * 70)

test_numbers = [5, 10, 15, 100, 255]

for num in test_numbers:
    reversed_once = reverse_bits_method1(num)[0]
    reversed_twice = reverse_bits_method1(reversed_once)[0]
    
    print(f"Original: {num:<6} → Reversed: {reversed_once:<6} → "
          f"Double reversed: {reversed_twice:<6} | Match: {num == reversed_twice}")