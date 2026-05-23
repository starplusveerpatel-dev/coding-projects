# Program to find all substrings of a string

def find_all_substrings(text):
    """
    This function finds and returns all possible substrings of a given string.
    """
    substrings = []
    length = len(text)
    
    # Loop through each starting position
    for i in range(length):
        # Loop through each ending position from current start
        for j in range(i + 1, length + 1):
            substring = text[i:j]
            substrings.append(substring)
    
    return substrings


# Main program
if __name__ == "__main__":
    # Get input from user
    input_string = input("Enter a string: ")
    
    # Find all substrings
    all_substrings = find_all_substrings(input_string)
    
    # Display results
    print(f"\nAll substrings of '{input_string}':")
    print(f"Total number of substrings: {len(all_substrings)}\n")
    
    for substring in all_substrings:
        print(substring)


# Alternative version - with unique substrings only
def find_unique_substrings(text):
    """
    Returns only unique substrings (no duplicates)
    """
    unique_subs = set()
    length = len(text)
    
    for i in range(length):
        for j in range(i + 1, length + 1):
            unique_subs.add(text[i:j])
    
    return sorted(unique_subs)


# Example usage with different approaches
print("\n" + "="*50)
print("EXAMPLE DEMONSTRATIONS")
print("="*50)

test_string = "abc"

# Method 1: All substrings
print(f"\n1. All substrings of '{test_string}':")
result1 = find_all_substrings(test_string)
for sub in result1:
    print(f"   {sub}")

# Method 2: Unique substrings only
print(f"\n2. Unique substrings of 'aab':")
result2 = find_unique_substrings("aab")
for sub in result2:
    print(f"   {sub}")

# Method 3: Substrings grouped by length
print(f"\n3. Substrings of '{test_string}' grouped by length:")
for length in range(1, len(test_string) + 1):
    print(f"   Length {length}:", end=" ")
    for i in range(len(test_string) - length + 1):
        print(test_string[i:i+length], end=" ")
    print()