# Program to find Least Common Multiple (LCM) of 2 or more numbers

import math
from functools import reduce

def find_gcd(a, b):
    """
    Method 1: Find GCD using Euclidean algorithm
    """
    while b:
        a, b = b, a % b
    return a


def find_lcm_two_numbers(a, b):
    """
    Method 2: Find LCM of two numbers using formula
    LCM(a, b) = (a × b) / GCD(a, b)
    """
    return abs(a * b) // find_gcd(a, b)


def find_lcm_multiple_numbers(numbers):
    """
    Method 3: Find LCM of multiple numbers using reduce
    """
    return reduce(find_lcm_two_numbers, numbers)


def find_lcm_using_builtin(a, b):
    """
    Method 4: Find LCM using Python's built-in math.gcd
    """
    return abs(a * b) // math.gcd(a, b)


def prime_factorization(n):
    """
    Method 5: Find prime factorization of a number
    """
    if n <= 0:
        return {}
    
    factors = {}
    d = 2
    
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    
    return factors


def find_lcm_using_prime_factors(numbers):
    """
    Method 6: Find LCM using prime factorization
    LCM = product of highest powers of all prime factors
    """
    if not numbers:
        return 0
    
    # Get prime factorizations
    all_factors = {}
    
    for num in numbers:
        factors = prime_factorization(num)
        
        for prime, count in factors.items():
            all_factors[prime] = max(all_factors.get(prime, 0), count)
    
    # Calculate LCM
    lcm = 1
    for prime, count in all_factors.items():
        lcm *= prime ** count
    
    return lcm


def find_lcm_iterative(numbers):
    """
    Method 7: Find LCM iteratively for multiple numbers
    """
    if not numbers:
        return 0
    
    lcm = numbers[0]
    
    for i in range(1, len(numbers)):
        lcm = find_lcm_two_numbers(lcm, numbers[i])
    
    return lcm


def display_factorization(n):
    """
    Display prime factorization of a number
    """
    factors = prime_factorization(n)
    
    if not factors:
        return "1"
    
    factor_str = " × ".join([f"{p}^{c}" if c > 1 else str(p) 
                             for p, c in sorted(factors.items())])
    return factor_str


def find_multiples(n, count=5):
    """
    Find first 'count' multiples of a number
    """
    return [n * i for i in range(1, count + 1)]


# Main program
print("="*70)
print("LEAST COMMON MULTIPLE (LCM) FINDER")
print("="*70)

# Menu
while True:
    print("\n" + "="*70)
    print("MENU")
    print("="*70)
    print("\n1. Find LCM of 2 numbers")
    print("2. Find LCM of multiple numbers")
    print("3. Find LCM using prime factorization")
    print("4. Compare LCM calculation methods")
    print("5. Find LCM with detailed steps")
    print("6. Exit")
    
    choice = input("\nEnter your choice (1-6): ")
    
    # Option 1: LCM of 2 numbers
    if choice == "1":
        print("\n" + "="*70)
        print("FIND LCM OF 2 NUMBERS")
        print("="*70)
        
        try:
            a = int(input("\nEnter first number: "))
            b = int(input("Enter second number: "))
            
            if a <= 0 or b <= 0:
                print("Please enter positive numbers!")
                continue
            
            lcm = find_lcm_two_numbers(a, b)
            gcd = find_gcd(a, b)
            
            print(f"\n--- Results ---")
            print(f"Number 1: {a}")
            print(f"Number 2: {b}")
            print(f"GCD({a}, {b}): {gcd}")
            print(f"LCM({a}, {b}): {lcm}")
            
            # Show formula
            print(f"\nFormula: LCM(a,b) = (a × b) / GCD(a,b)")
            print(f"LCM({a}, {b}) = ({a} × {b}) / {gcd}")
            print(f"LCM({a}, {b}) = {a * b} / {gcd}")
            print(f"LCM({a}, {b}) = {lcm}")
            
            # Show common multiples
            print(f"\nFirst 5 common multiples: ", end="")
            multiples = [lcm * i for i in range(1, 6)]
            print(", ".join(map(str, multiples)))
        
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    
    # Option 2: LCM of multiple numbers
    elif choice == "2":
        print("\n" + "="*70)
        print("FIND LCM OF MULTIPLE NUMBERS")
        print("="*70)
        
        try:
            user_input = input("\nEnter numbers separated by space: ")
            numbers = [int(x) for x in user_input.split()]
            
            if len(numbers) < 2:
                print("Please enter at least 2 numbers!")
                continue
            
            if any(n <= 0 for n in numbers):
                print("Please enter only positive numbers!")
                continue
            
            lcm = find_lcm_multiple_numbers(numbers)
            
            print(f"\n--- Results ---")
            print(f"Numbers: {numbers}")
            print(f"LCM: {lcm}")
            
            # Verify by checking divisibility
            print(f"\nVerification (all numbers divide LCM evenly):")
            for num in numbers:
                quotient = lcm // num
                print(f"  {lcm} ÷ {num} = {quotient}")
        
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    
    # Option 3: LCM using prime factorization
    elif choice == "3":
        print("\n" + "="*70)
        print("FIND LCM USING PRIME FACTORIZATION")
        print("="*70)
        
        try:
            user_input = input("\nEnter numbers separated by space: ")
            numbers = [int(x) for x in user_input.split()]
            
            if len(numbers) < 2:
                print("Please enter at least 2 numbers!")
                continue
            
            if any(n <= 0 for n in numbers):
                print("Please enter only positive numbers!")
                continue
            
            print(f"\n--- Prime Factorization ---")
            
            all_factors = {}
            for num in numbers:
                factors = prime_factorization(num)
                factor_str = display_factorization(num)
                print(f"{num} = {factor_str}")
                
                for prime, count in factors.items():
                    all_factors[prime] = max(all_factors.get(prime, 0), count)
            
            # Calculate LCM
            print(f"\n--- LCM Calculation ---")
            print(f"Take highest power of each prime factor:")
            
            lcm_factors = []
            for prime in sorted(all_factors.keys()):
                count = all_factors[prime]
                lcm_factors.append(f"{prime}^{count}" if count > 1 else str(prime))
            
            print(f"LCM = {' × '.join(lcm_factors)}")
            
            lcm = find_lcm_using_prime_factors(numbers)
            print(f"LCM = {lcm}")
        
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    
    # Option 4: Compare methods
    elif choice == "4":
        print("\n" + "="*70)
        print("COMPARE LCM CALCULATION METHODS")
        print("="*70)
        
        try:
            user_input = input("\nEnter numbers separated by space: ")
            numbers = [int(x) for x in user_input.split()]
            
            if len(numbers) < 2:
                print("Please enter at least 2 numbers!")
                continue
            
            if any(n <= 0 for n in numbers):
                print("Please enter only positive numbers!")
                continue
            
            print(f"\n--- Results from Different Methods ---")
            
            # Method 1: Iterative
            lcm1 = find_lcm_iterative(numbers)
            print(f"Method 1 (Iterative): {lcm1}")
            
            # Method 2: Using reduce
            lcm2 = find_lcm_multiple_numbers(numbers)
            print(f"Method 2 (Reduce): {lcm2}")
            
            # Method 3: Prime factorization
            lcm3 = find_lcm_using_prime_factors(numbers)
            print(f"Method 3 (Prime Factorization): {lcm3}")
            
            # Verify all methods give same result
            print(f"\nAll methods match: {lcm1 == lcm2 == lcm3}")
        
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    
    # Option 5: Detailed steps
    elif choice == "5":
        print("\n" + "="*70)
        print("FIND LCM WITH DETAILED STEPS")
        print("="*70)
        
        try:
            user_input = input("\nEnter numbers separated by space: ")
            numbers = [int(x) for x in user_input.split()]
            
            if len(numbers) < 2:
                print("Please enter at least 2 numbers!")
                continue
            
            if any(n <= 0 for n in numbers):
                print("Please enter only positive numbers!")
                continue
            
            print(f"\n--- STEP BY STEP SOLUTION ---")
            print(f"Numbers: {numbers}\n")
            
            # Step 1: Prime factorization
            print("STEP 1: Prime Factorization")
            print("-" * 70)
            
            all_factors = {}
            for num in numbers:
                factors = prime_factorization(num)
                factor_str = display_factorization(num)
                print(f"{num:>3} = {factor_str}")
                
                for prime, count in factors.items():
                    all_factors[prime] = max(all_factors.get(prime, 0), count)
            
            # Step 2: Identify highest powers
            print("\nSTEP 2: Identify Highest Powers of Each Prime")
            print("-" * 70)
            
            for prime in sorted(all_factors.keys()):
                count = all_factors[prime]
                print(f"Prime {prime}: highest power is {prime}^{count}")
            
            # Step 3: Multiply to get LCM
            print("\nSTEP 3: Multiply Highest Powers")
            print("-" * 70)
            
            lcm_factors = []
            for prime in sorted(all_factors.keys()):
                count = all_factors[prime]
                lcm_factors.append(prime ** count)
            
            expression = " × ".join(map(str, lcm_factors))
            print(f"{expression}")
            
            lcm = find_lcm_using_prime_factors(numbers)
            
            # Calculate step by step
            result = 1
            for factor in lcm_factors:
                result *= factor
                print(f"= {result}")
            
            print(f"\nLCM = {lcm}")
            
            # Verification
            print("\nSTEP 4: Verification")
            print("-" * 70)
            
            for num in numbers:
                quotient = lcm // num
                remainder = lcm % num
                status = "✓" if remainder == 0 else "✗"
                print(f"{status} {lcm} ÷ {num} = {quotient} (remainder: {remainder})")
        
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
    
    # Option 6: Exit
    elif choice == "6":
        print("\nThank you for using LCM Finder!")
        break
    
    else:
        print("\nInvalid choice! Please try again.")


# Example demonstrations
print("\n" + "="*70)
print("EXAMPLE PROBLEMS")
print("="*70)

# Example 1
print("\n1. EXAMPLE: LCM of 12 and 18")
print("-" * 70)

a, b = 12, 18
gcd = find_gcd(a, b)
lcm = find_lcm_two_numbers(a, b)

print(f"Numbers: {a}, {b}")
print(f"GCD({a}, {b}) = {gcd}")
print(f"LCM({a}, {b}) = {lcm}")
print(f"\nPrime factorization:")
print(f"12 = {display_factorization(12)}")
print(f"18 = {display_factorization(18)}")
print(f"LCM = 2² × 3² = {lcm}")

# Example 2
print("\n2. EXAMPLE: LCM of 4, 6, and 8")
print("-" * 70)

numbers = [4, 6, 8]
lcm = find_lcm_multiple_numbers(numbers)

print(f"Numbers: {numbers}")
print(f"LCM = {lcm}")
print(f"\nPrime factorization:")
for num in numbers:
    print(f"{num} = {display_factorization(num)}")

# Example 3
print("\n3. EXAMPLE: LCM of 10, 15, and 20")
print("-" * 70)

numbers = [10, 15, 20]
lcm = find_lcm_multiple_numbers(numbers)

print(f"Numbers: {numbers}")
print(f"LCM = {lcm}")

# Example 4
print("\n4. EXAMPLE: Common multiples of 6 and 8")
print("-" * 70)

a, b = 6, 8
lcm = find_lcm_two_numbers(a, b)

print(f"Multiples of {a}: ", end="")
print(", ".join(map(str, find_multiples(a, 10))))

print(f"Multiples of {b}: ", end="")
print(", ".join(map(str, find_multiples(b, 10))))

print(f"\nLCM({a}, {b}) = {lcm}")
print(f"First 5 common multiples: {find_multiples(lcm, 5)}")


# Quick Reference Table
print("\n" + "="*70)
print("QUICK REFERENCE TABLE")
print("="*70)

print("\nLCM of common number pairs:")
print("-" * 70)

pairs = [(2, 3), (4, 6), (6, 9), (8, 12), (10, 15), (12, 18), (15, 20)]

print(f"{'Numbers':<15} {'GCD':<8} {'LCM':<10}")
print("-" * 70)

for a, b in pairs:
    gcd = find_gcd(a, b)
    lcm = find_lcm_two_numbers(a, b)
    print(f"{a}, {b:<10} {gcd:<8} {lcm:<10}")