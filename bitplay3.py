# Program to find all consecutive 1s in binary representation of a number

def find_consecutive_ones(num):
    """
    Finds all sequences of consecutive 1s in the binary representation
    """
    # Convert number to binary (without '0b' prefix)
    binary = bin(num)[2:]
    
    consecutive_groups = []
    count = 0
    start_pos = -1
    
    # Iterate through binary string
    for i in range(len(binary)):
        if binary[i] == '1':
            if count == 0:
                start_pos = i
            count += 1
        else:
            if count > 0:
                consecutive_groups.append({
                    'sequence': '1' * count,
                    'length': count,
                    'position': start_pos
                })
                count = 0
    
    # Check if last sequence was all 1s
    if count > 0:
        consecutive_groups.append({
            'sequence': '1' * count,
            'length': count,
            'position': start_pos
        })
    
    return binary, consecutive_groups


def find_max_consecutive_ones(num):
    """
    Finds the maximum length of consecutive 1s
    """
    binary = bin(num)[2:]
    max_count = 0
    current_count = 0
    
    for bit in binary:
        if bit == '1':
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0
    
    return max_count


# Main program
print("="*60)
print("FIND CONSECUTIVE 1s IN BINARY REPRESENTATION")
print("="*60)

# Get input from user
number = int(input("\nEnter a number: "))

# Find consecutive 1s
binary_rep, groups = find_consecutive_ones(number)

# Display results
print(f"\nNumber: {number}")
print(f"Binary: {binary_rep}")
print(f"\nTotal consecutive groups of 1s: {len(groups)}")

if groups:
    print("\nDetails of consecutive 1s:")
    print("-" * 60)
    for idx, group in enumerate(groups, 1):
        print(f"Group {idx}:")
        print(f"  Sequence: {group['sequence']}")
        print(f"  Length: {group['length']}")
        print(f"  Starting position: {group['position']}")
        print()
    
    # Find maximum consecutive 1s
    max_ones = find_max_consecutive_ones(number)
    print(f"Maximum consecutive 1s: {max_ones}")
else:
    print("\nNo consecutive 1s found!")


# Additional examples
print("\n" + "="*60)
print("EXAMPLE DEMONSTRATIONS")
print("="*60)

test_numbers = [15, 23, 127, 255, 1023]

for num in test_numbers:
    binary, groups = find_consecutive_ones(num)
    max_ones = find_max_consecutive_ones(num)
    
    print(f"\nNumber: {num}")
    print(f"Binary: {binary}")
    print(f"Groups of consecutive 1s: {len(groups)}")
    
    for group in groups:
        print(f"  - {group['sequence']} (length: {group['length']})")
    
    print(f"Max consecutive 1s: {max_ones}")


# Bonus: Bit manipulation approach
print("\n" + "="*60)
print("BIT MANIPULATION APPROACH")
print("="*60)

def count_consecutive_using_bits(n):
    """
    Alternative method using bit manipulation
    """
    count = 0
    max_count = 0
    
    while n != 0:
        # Check if rightmost bit is 1
        if n & 1:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0
        
        # Right shift by 1
        n = n >> 1
    
    return max_count

print("\nUsing bit manipulation method:")
test_num = 29
print(f"Number: {test_num}")
print(f"Binary: {bin(test_num)[2:]}")
print(f"Max consecutive 1s: {count_consecutive_using_bits(test_num)}")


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
        binary, groups = find_consecutive_ones(num)
        
        print(f"Binary: {binary}")
        
        if groups:
            for i, group in enumerate(groups, 1):
                print(f"Group {i}: {'1'*group['length']} at position {group['position']}")
        else:
            print("No consecutive 1s found!")
            
    except ValueError:
        print("Please enter a valid number!")