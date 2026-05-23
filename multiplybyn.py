# Program to multiply n to m using 2 functions: 1 iteration and n iterations

import time
from collections import defaultdict

class MultiplicationAnalyzer:
    """Analyzes multiplication methods"""
    
    def __init__(self):
        self.operation_count = 0
        self.execution_time = 0
        self.iterations = 0


# Method 1: Using multiplication operator (1 operation)
def multiply_single_operation(n, m):
    """
    Multiply n to m using single multiplication operation
    
    Time Complexity: O(1)
    Space Complexity: O(1)
    Operations: 1
    """
    result = n * m
    return result


# Method 2: Using iteration (n iterations of addition)
def multiply_using_iterations(n, m):
    """
    Multiply n to m using n iterations of addition
    n × m = m + m + m + ... (n times)
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    Operations: n
    """
    result = 0
    iteration_count = 0
    
    for i in range(n):
        result += m
        iteration_count += 1
    
    return result, iteration_count


# Method 3: Using recursion with n iterations (tail recursion)
def multiply_using_recursion(n, m, current=0, count=0):
    """
    Multiply n to m using recursion
    
    Time Complexity: O(n)
    Space Complexity: O(n) - due to call stack
    Operations: n
    """
    if current == n:
        return 0, count
    
    remainder, final_count = multiply_using_recursion(n, m, current + 1, count + 1)
    return m + remainder, final_count


# Method 4: Using while loop (n iterations)
def multiply_using_while_loop(n, m):
    """
    Multiply n to m using while loop
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    Operations: n
    """
    result = 0
    count = 0
    
    while count < n:
        result += m
        count += 1
    
    return result, count


# Method 5: Using Russian Peasant Multiplication (binary multiplication)
def multiply_using_binary(n, m):
    """
    Multiply n to m using binary/Russian peasant method
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    Operations: log n
    """
    result = 0
    operation_count = 0
    
    # Convert n to binary and process
    while n > 0:
        operation_count += 1
        
        if n & 1:  # If n is odd
            result += m
        
        m = m << 1  # Multiply m by 2 (shift left)
        n = n >> 1  # Divide n by 2 (shift right)
    
    return result, operation_count


# Main program
print("="*70)
print("MULTIPLY N TO M USING DIFFERENT METHODS")
print("="*70)

print("\nThis program demonstrates different approaches to multiply n × m")

# Menu
while True:
    print("\n" + "="*70)
    print("MENU")
    print("="*70)
    print("\n1. Compare all multiplication methods")
    print("2. Detailed analysis of Method 1 (Single Operation)")
    print("3. Detailed analysis of Method 2 (n Iterations)")
    print("4. Step-by-step execution of both methods")
    print("5. Performance comparison for large numbers")
    print("6. Complexity analysis table")
    print("7. Exit")
    
    choice = input("\nEnter your choice (1-7): ")
    
    # Option 1: Compare all methods
    if choice == "1":
        print("\n" + "="*70)
        print("COMPARE ALL MULTIPLICATION METHODS")
        print("="*70)
        
        try:
            n = int(input("\nEnter n: "))
            m = int(input("Enter m: "))
            
            print(f"\nCalculating {n} × {m}:")
            print("-" * 70)
            
            # Method 1: Single operation
            start = time.time()
            result1 = multiply_single_operation(n, m)
            time1 = (time.time() - start) * 1000000  # Convert to microseconds
            
            # Method 2: n iterations (addition)
            start = time.time()
            result2, iters2 = multiply_using_iterations(n, m)
            time2 = (time.time() - start) * 1000000
            
            # Method 4: While loop
            start = time.time()
            result4, iters4 = multiply_using_while_loop(n, m)
            time4 = (time.time() - start) * 1000000
            
            # Method 5: Binary multiplication
            start = time.time()
            result5, iters5 = multiply_using_binary(n, m)
            time5 = (time.time() - start) * 1000000
            
            print(f"\n{'Method':<30} {'Result':<15} {'Operations':<15} {'Time (µs)':<15}")
            print("-" * 70)
            print(f"{'1. Single Operation':<30} {result1:<15} {'1':<15} {time1:<15.4f}")
            print(f"{'2. n Iterations (for loop)':<30} {result2:<15} {n:<15} {time2:<15.4f}")
            print(f"{'4. While loop':<30} {result4:<15} {iters4:<15} {time4:<15.4f}")
            print(f"{'5. Binary multiplication':<30} {result5:<15} {iters5:<15} {time5:<15.4f}")
            
            # Verify all methods give same result
            print(f"\nAll results match: {result1 == result2 == result4 == result5}")
            
            # Show speedup
            if time2 > 0:
                speedup = time2 / time1
                print(f"Method 1 is {speedup:.2f}x faster than Method 2")
            
        except ValueError:
            print("Invalid input! Please enter valid integers.")
    
    # Option 2: Detailed analysis of Method 1
    elif choice == "2":
        print("\n" + "="*70)
        print("METHOD 1: SINGLE OPERATION MULTIPLICATION")
        print("="*70)
        
        print("\nMethod Definition:")
        print("-" * 70)
        print("""
def multiply_single_operation(n, m):
    result = n * m
    return result
        """)
        
        print("\nCharacteristics:")
        print("-" * 70)
        print("• Uses built-in multiplication operator (*)")
        print("• Executes in single operation")
        print("• Time Complexity: O(1) - Constant time")
        print("• Space Complexity: O(1) - Constant space")
        print("• Number of operations: 1")
        print("• Independent of input size (n and m)")
        
        try:
            n = int(input("\nEnter n: "))
            m = int(input("Enter m: "))
            
            # Detailed execution
            print(f"\nExecution: {n} × {m}")
            print("-" * 70)
            print(f"Step 1: result = {n} * {m}")
            print(f"Step 2: return {n * m}")
            
            result = multiply_single_operation(n, m)
            print(f"\nResult: {result}")
            
            # Timing comparison
            print("\nPerformance Analysis:")
            print("-" * 70)
            
            times = []
            for _ in range(1000000):
                start = time.time()
                multiply_single_operation(n, m)
                times.append((time.time() - start) * 1000000)
            
            avg_time = sum(times) / len(times)
            min_time = min(times)
            max_time = max(times)
            
            print(f"Average time: {avg_time:.6f} microseconds")
            print(f"Min time: {min_time:.6f} microseconds")
            print(f"Max time: {max_time:.6f} microseconds")
            
        except ValueError:
            print("Invalid input!")
    
    # Option 3: Detailed analysis of Method 2
    elif choice == "3":
        print("\n" + "="*70)
        print("METHOD 2: ITERATIVE MULTIPLICATION (n ITERATIONS)")
        print("="*70)
        
        print("\nMethod Definition:")
        print("-" * 70)
        print("""
def multiply_using_iterations(n, m):
    result = 0
    for i in range(n):
        result += m
    return result
        """)
        
        print("\nHow it works:")
        print("-" * 70)
        print("n × m = m + m + m + ... (n times)")
        print("• Initializes result to 0")
        print("• Adds m to result, n times")
        print("• Returns final result")
        
        print("\nCharacteristics:")
        print("-" * 70)
        print("• Uses iterative addition")
        print("• Executes n operations")
        print("• Time Complexity: O(n) - Linear time")
        print("• Space Complexity: O(1) - Constant space")
        print("• Number of operations: n")
        print("• Scales linearly with n")
        
        try:
            n = int(input("\nEnter n: "))
            m = int(input("Enter m: "))
            
            # Show step-by-step execution
            print(f"\nStep-by-step execution of {n} × {m}:")
            print("-" * 70)
            
            result = 0
            for i in range(min(n, 10)):  # Show first 10 steps
                result += m
                print(f"Iteration {i+1}: result = {result}")
            
            if n > 10:
                print(f"... ({n-10} more iterations) ...")
                result = 0
                for i in range(n):
                    result += m
                print(f"Final result: {result}")
            else:
                print(f"\nFinal Result: {result}")
            
            # Verify
            final_result, iterations = multiply_using_iterations(n, m)
            print(f"\nVerification: {n} × {m} = {final_result}")
            print(f"Total iterations: {iterations}")
            
        except ValueError:
            print("Invalid input!")
    
    # Option 4: Step-by-step execution
    elif choice == "4":
        print("\n" + "="*70)
        print("STEP-BY-STEP EXECUTION COMPARISON")
        print("="*70)
        
        try:
            n = int(input("\nEnter n: "))
            m = int(input("Enter m: "))
            
            print(f"\nMultiplying {n} × {m}")
            print("="*70)
            
            # Method 1
            print("\nMETHOD 1: SINGLE OPERATION")
            print("-" * 70)
            print("Code:")
            print(f"  result = {n} * {m}")
            print(f"\nExecution:")
            print(f"  1 operation: multiplication")
            result1 = multiply_single_operation(n, m)
            print(f"\nResult: {result1}")
            
            # Method 2
            print("\n\nMETHOD 2: ITERATIVE (n ITERATIONS)")
            print("-" * 70)
            print("Code:")
            print(f"  result = 0")
            print(f"  for i in range({n}):")
            print(f"      result += {m}")
            
            print(f"\nExecution:")
            result = 0
            for i in range(min(n, 5)):
                result += m
                print(f"  Iteration {i+1}: result = 0 + {m} = {result}")
            
            if n > 5:
                print(f"  ... ({n-5} more iterations) ...")
                result = 0
                for i in range(n):
                    result += m
            
            print(f"  Total iterations: {n}")
            print(f"\nResult: {result}")
            
            # Comparison
            print("\n\nCOMPARISON")
            print("-" * 70)
            print(f"Method 1 operations: 1")
            print(f"Method 2 operations: {n}")
            print(f"Ratio: {n}:1")
            print(f"\nFor n={n}, Method 2 requires {n}x more operations!")
            
        except ValueError:
            print("Invalid input!")
    
    # Option 5: Performance for large numbers
    elif choice == "5":
        print("\n" + "="*70)
        print("PERFORMANCE COMPARISON FOR LARGE NUMBERS")
        print("="*70)
        
        print("\nTesting with different values of n and m:")
        print("-" * 70)
        
        test_cases = [
            (10, 5),
            (100, 7),
            (1000, 13),
            (10000, 99),
        ]
        
        print(f"\n{'n':<10} {'m':<10} {'Method 1 Time (µs)':<20} {'Method 2 Time (µs)':<20} {'Speedup':<15}")
        print("-" * 70)
        
        for n, m in test_cases:
            # Method 1
            start = time.time()
            result1 = multiply_single_operation(n, m)
            time1 = (time.time() - start) * 1000000
            
            # Method 2
            start = time.time()
            result2, _ = multiply_using_iterations(n, m)
            time2 = (time.time() - start) * 1000000
            
            speedup = time2 / time1 if time1 > 0 else 0
            
            print(f"{n:<10} {m:<10} {time1:<20.4f} {time2:<20.4f} {speedup:<15.2f}x")
        
        print("\nObservations:")
        print("-" * 70)
        print("• Method 1 (single operation) time stays roughly constant")
        print("• Method 2 (n iterations) time increases with n")
        print("• As n increases, the speedup increases")
        print("• Method 1 is clearly more efficient for large n")
    
    # Option 6: Complexity analysis table
    elif choice == "6":
        print("\n" + "="*70)
        print("COMPLEXITY ANALYSIS TABLE")
        print("="*70)
        
        print("\nComparison of all multiplication methods:")
        print("-" * 70)
        
        methods = [
            ("Single Operation (*)", "O(1)", "O(1)", "1", "Built-in operator"),
            ("For Loop (iterations)", "O(n)", "O(1)", "n", "Addition loop"),
            ("While Loop (iterations)", "O(n)", "O(1)", "n", "Addition loop"),
            ("Recursion", "O(n)", "O(n)", "n", "Call stack overhead"),
            ("Binary Multiplication", "O(log n)", "O(1)", "log n", "Bit operations"),
        ]
        
        print(f"{'Method':<25} {'Time':<12} {'Space':<12} {'Operations':<15} {'Notes':<25}")
        print("-" * 70)
        
        for method, time_comp, space_comp, ops, notes in methods:
            print(f"{method:<25} {time_comp:<12} {space_comp:<12} {ops:<15} {notes:<25}")
        
        print("\n\nDetailed Complexity Analysis:")
        print("-" * 70)
        
        print("""
1. SINGLE OPERATION O(1):
   • Constant time regardless of n
   • Most efficient method
   • Uses hardware multiplication
   
2. ITERATIVE (n iterations) O(n):
   • Time grows linearly with n
   • Simple implementation
   • Useful for understanding multiplication
   
3. BINARY MULTIPLICATION O(log n):
   • Time grows logarithmically
   • More efficient than iterative
   • Uses bit shifting operations
   
GROWTH COMPARISON:
   n=10:    1 ops vs 10 ops vs 3-4 ops
   n=100:   1 ops vs 100 ops vs 6-7 ops
   n=1000:  1 ops vs 1000 ops vs 9-10 ops
""")
    
    # Option 7: Exit
    elif choice == "7":
        print("\nThank you for using the Multiplication Methods Analyzer!")
        break
    
    else:
        print("\nInvalid choice! Please try again.")


# Example demonstrations
print("\n" + "="*70)
print("EXAMPLE DEMONSTRATIONS")
print("="*70)

print("\n1. EXAMPLE: Multiply 5 × 7")
print("-" * 70)

n, m = 5, 7

print(f"\nMethod 1 (Single Operation):")
result1 = multiply_single_operation(n, m)
print(f"  result = {n} * {m} = {result1}")
print(f"  Operations: 1")

print(f"\nMethod 2 (n Iterations):")
result2, iters = multiply_using_iterations(n, m)
print(f"  result = 0")
for i in range(1, n+1):
    cumulative = m * i
    print(f"  Iteration {i}: result = result + {m} = {cumulative}")
print(f"  Operations: {iters}")

print(f"\nBoth methods give result: {result1}")

print("\n2. EXAMPLE: Multiply 10 × 3")
print("-" * 70)

n, m = 10, 3

print(f"\nMethod 2 (Iterative Explanation):")
print(f"10 × 3 = 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3")
print(f"       = {m * n}")
print(f"Iterations required: {n}")

print(f"\nMethod 1 (Single Operation Explanation):")
print(f"10 × 3 = {n * m}")
print(f"Iterations required: 1")

print(f"\nDifference: Method 1 is {n} times faster!")

print("\n3. PERFORMANCE SCALING EXAMPLE")
print("-" * 70)

print(f"\n{'n':<10} {'Method 1 Ops':<20} {'Method 2 Ops':<20} {'Difference':<20}")
print("-" * 70)

for n in [10, 100, 1000, 10000]:
    ops1 = 1
    ops2 = n
    diff = ops2 - ops1
    print(f"{n:<10} {ops1:<20} {ops2:<20} {diff:<20}")

print("\nConclusion: As n increases, the gap in performance widens!")

# Theory explanation
print("\n" + "="*70)
print("MATHEMATICAL THEORY")
print("="*70)

theory = """
MULTIPLICATION PRINCIPLE:
═══════════════════════════════════════════════════════════════════════

Method 1: Direct Multiplication
  n × m = result (single operation)
  Time: O(1)
  Space: O(1)

Method 2: Iterative Addition
  n × m = m + m + m + ... (n times)
  result = 0
  for i = 1 to n:
      result = result + m
  
  Time: O(n)
  Space: O(1)

Mathematical Proof:
───────────────────────────────────────────────────────────────────────
n × m = m + m + m + ... + m (n times)
      = Σ(m) for i=1 to n
      = n·m

Example: 5 × 7
  5 × 7 = 7 + 7 + 7 + 7 + 7 = 35
  Iterations: 5

═══════════════════════════════════════════════════════════════════════
"""

print(theory)

# Complexity comparison graph
print("\nCOMPLEXITY GROWTH VISUALIZATION:")
print("-" * 70)

print("\nFor m = 1 (showing only iteration count):")
print("\nn        Method 1 Ops    Method 2 Ops")
print("-" * 40)

for n in range(1, 11):
    ops1 = 1
    ops2 = n
    bar1 = "█" * ops1
    bar2 = "█" * (ops2 // 2)
    print(f"{n:<3}      {bar1:<15} {bar2}")

print("\nNotice: Method 1 bar stays same, Method 2 grows linearly!")