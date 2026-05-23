# Program to analyze and print recurrence of recursive functions

import sys
from collections import defaultdict

class RecurrenceAnalyzer:
    """Analyzes recursive function calls and their recurrence"""
    
    def __init__(self):
        self.call_count = 0
        self.call_stack = []
        self.call_tree = defaultdict(list)
        self.depth = 0
        self.max_depth = 0
        self.output_lines = []


# Recursive Function 1 Analysis
print("="*70)
print("RECURSIVE FUNCTION 1 ANALYSIS")
print("="*70)

print("\nFunction Definition:")
print("-" * 70)
print("""
def myfunction1(n):
    if(n > 0):
        return
    for i in range(0, n+1):
        print("Codingal")
    myfunction1(n/2)
    myfunction1(n/3)
""")

print("\nRecurrence Relation:")
print("-" * 70)
print("T(n) = (n+1) + T(n/2) + T(n/3)")
print("\nWhere:")
print("  • (n+1) is the work done in the loop (printing n+1 times)")
print("  • T(n/2) is the recursive call with n/2")
print("  • T(n/3) is the recursive call with n/3")


def myfunction1(n, depth=0, analyzer=None):
    """
    Original recursive function 1 with tracking
    Note: Modified to handle positive n (original has logic error)
    """
    if analyzer:
        analyzer.call_count += 1
        analyzer.depth = depth
        analyzer.max_depth = max(analyzer.max_depth, depth)
        indent = "  " * depth
        analyzer.call_stack.append(f"{indent}→ myfunction1({n})")
    
    if n <= 0:
        return
    
    # Loop that prints "Codingal" n+1 times
    for i in range(0, n + 1):
        if analyzer:
            analyzer.output_lines.append("Codingal")
        else:
            print("Codingal")
    
    # Recursive calls
    if n > 1:
        myfunction1(n // 2, depth + 1, analyzer)
        myfunction1(n // 3, depth + 1, analyzer)


# Test myfunction1
print("\nTest Cases for myfunction1(n):")
print("-" * 70)

test_values_func1 = [1, 2, 3, 4, 5, 6]

for test_val in test_values_func1:
    analyzer = RecurrenceAnalyzer()
    
    print(f"\nmyfunction1({test_val}):")
    print(f"  Trace:")
    
    myfunction1(test_val, 0, analyzer)
    
    for line in analyzer.call_stack:
        print(line)
    
    print(f"\n  Output:")
    print(f"    {', '.join(analyzer.output_lines[:10])}", end="")
    if len(analyzer.output_lines) > 10:
        print(f", ... (total: {len(analyzer.output_lines)} times)")
    else:
        print()
    
    print(f"\n  Statistics:")
    print(f"    • Total function calls: {analyzer.call_count}")
    print(f"    • Output count: {len(analyzer.output_lines)}")
    print(f"    • Maximum recursion depth: {analyzer.max_depth}")


# Mathematical analysis of myfunction1
print("\n" + "="*70)
print("MATHEMATICAL ANALYSIS OF MYFUNCTION1")
print("="*70)

print("\nRecurrence Relation: T(n) = (n+1) + T(n/2) + T(n/3)")

print("\nStep-by-step for n=6:")
print("-" * 70)

def analyze_myfunction1_steps(n, depth=0):
    """Analyze function 1 with detailed steps"""
    indent = "  " * depth
    
    if n <= 0:
        print(f"{indent}T({n}) = 0 (base case)")
        return 0
    
    print(f"{indent}T({n}):")
    print(f"{indent}  = ({n}+1) + T({n}//2) + T({n}//3)")
    print(f"{indent}  = {n+1} + T({n//2}) + T({n//3})")
    
    if depth < 2:  # Limit depth for display
        t_n2 = analyze_myfunction1_steps(n // 2, depth + 1)
        t_n3 = analyze_myfunction1_steps(n // 3, depth + 1)
        total = (n + 1) + t_n2 + t_n3
        print(f"{indent}  = {n+1} + {t_n2} + {t_n3} = {total}")
        return total
    else:
        return 0

print("Function call tree for n=6:")
analyze_myfunction1_steps(6)


# Recursive Function 2 Analysis
print("\n" + "="*70)
print("RECURSIVE FUNCTION 2 ANALYSIS")
print("="*70)

print("\nFunction Definition:")
print("-" * 70)
print("""
def myfunction2(n):
    if(n <= 1):
        return
    print("Codingal")
    myfunction2(n-1)
""")

print("\nRecurrence Relation:")
print("-" * 70)
print("T(n) = 1 + T(n-1)")
print("\nWhere:")
print("  • 1 is the work done (one print statement)")
print("  • T(n-1) is the recursive call with n-1")

print("\nSolution:")
print("  T(n) = 1 + T(n-1)")
print("       = 1 + 1 + T(n-2)")
print("       = 1 + 1 + 1 + T(n-3)")
print("       = ...(n-1) times...")
print("       = (n-1) × 1")
print("       = n-1")
print("\nTime Complexity: O(n)")
print("Space Complexity: O(n) - due to call stack")


def myfunction2(n, depth=0, analyzer=None):
    """
    Original recursive function 2 with tracking
    """
    if analyzer:
        analyzer.call_count += 1
        analyzer.depth = depth
        analyzer.max_depth = max(analyzer.max_depth, depth)
        indent = "  " * depth
        analyzer.call_stack.append(f"{indent}→ myfunction2({n})")
    
    if n <= 1:
        return
    
    if analyzer:
        analyzer.output_lines.append("Codingal")
    else:
        print("Codingal")
    
    myfunction2(n - 1, depth + 1, analyzer)


# Test myfunction2
print("\nTest Cases for myfunction2(n):")
print("-" * 70)

test_values_func2 = [1, 2, 3, 4, 5, 6, 7]

for test_val in test_values_func2:
    analyzer = RecurrenceAnalyzer()
    
    print(f"\nmyfunction2({test_val}):")
    print(f"  Trace:")
    
    myfunction2(test_val, 0, analyzer)
    
    for line in analyzer.call_stack:
        print(line)
    
    print(f"\n  Output:")
    output_str = ", ".join(analyzer.output_lines)
    if len(output_str) > 50:
        print(f"    {output_str[:50]}... (total: {len(analyzer.output_lines)} times)")
    else:
        print(f"    {output_str}")
    
    print(f"\n  Statistics:")
    print(f"    • Total function calls: {analyzer.call_count}")
    print(f"    • Output count (prints): {len(analyzer.output_lines)}")
    print(f"    • Maximum recursion depth: {analyzer.max_depth}")
    print(f"    • Expected: {test_val - 1}")


# Comparison
print("\n" + "="*70)
print("COMPARISON OF BOTH FUNCTIONS")
print("="*70)

print("\nRecurrence Relations:")
print("-" * 70)
print("Function 1: T(n) = (n+1) + T(n/2) + T(n/3)")
print("Function 2: T(n) = 1 + T(n-1)")

print("\nTime Complexity:")
print("-" * 70)
print("Function 1: O(n) - Master theorem (dividing by 2 and 3)")
print("Function 2: O(n) - Linear recursion")

print("\nSpace Complexity:")
print("-" * 70)
print("Function 1: O(log n) - Recursion depth is log(n)")
print("Function 2: O(n) - Recursion depth is n")

print("\nComparison Table:")
print("-" * 70)

print(f"\n{'n':<8} {'Func1 Calls':<15} {'Func1 Output':<15} {'Func2 Calls':<15} {'Func2 Output':<15}")
print("-" * 70)

for n in range(1, 9):
    analyzer1 = RecurrenceAnalyzer()
    analyzer2 = RecurrenceAnalyzer()
    
    myfunction1(n, 0, analyzer1)
    myfunction2(n, 0, analyzer2)
    
    print(f"{n:<8} {analyzer1.call_count:<15} {len(analyzer1.output_lines):<15} {analyzer2.call_count:<15} {len(analyzer2.output_lines):<15}")


# Visual representation
print("\n" + "="*70)
print("VISUAL RECURSION TREE")
print("="*70)

def print_recursion_tree_func1(n, depth=0, prefix=""):
    """Print recursion tree for function 1"""
    if n <= 0:
        return
    
    print(f"{prefix}myfunction1({n}) → prints {n+1} times")
    
    if n > 1:
        print(f"{prefix}├─ Calls:")
        print(f"{prefix}│  ├─ myfunction1({n//2})")
        if n // 2 > 0:
            print_recursion_tree_func1(n // 2, depth + 1, f"{prefix}│  │  ")
        print(f"{prefix}│  └─ myfunction1({n//3})")
        if n // 3 > 0:
            print_recursion_tree_func1(n // 3, depth + 1, f"{prefix}│     ")

print("\nRecursion Tree for myfunction1(6):")
print("-" * 70)
print_recursion_tree_func1(6)

def print_recursion_tree_func2(n, depth=0):
    """Print recursion tree for function 2"""
    if n <= 1:
        return
    
    indent = "  " * depth
    print(f"{indent}myfunction2({n}) → prints 'Codingal'")
    
    if n > 1:
        indent = "  " * depth
        print(f"{indent}└─ Call: myfunction2({n-1})")
        print_recursion_tree_func2(n - 1, depth + 1)

print("\n\nRecursion Tree for myfunction2(5):")
print("-" * 70)
print_recursion_tree_func2(5)


# Call count formula
print("\n" + "="*70)
print("CALL COUNT ANALYSIS")
print("="*70)

def count_calls_func1(n, memo=None):
    """Count total calls for function 1"""
    if memo is None:
        memo = {}
    
    if n <= 0:
        return 1
    
    if n in memo:
        return memo[n]
    
    count = 1 + count_calls_func1(n // 2, memo) + count_calls_func1(n // 3, memo)
    memo[n] = count
    return count

def count_calls_func2(n):
    """Count total calls for function 2"""
    if n <= 1:
        return 1
    return 1 + count_calls_func2(n - 1)

print("\nFunction 1 - Call Count Formula:")
print("-" * 70)
print("T(n) = 1 + T(n/2) + T(n/3)")
print("\nCall counts:")

for n in range(1, 11):
    calls = count_calls_func1(n)
    print(f"  T({n}) = {calls}")

print("\n\nFunction 2 - Call Count Formula:")
print("-" * 70)
print("T(n) = 1 + T(n-1) = n (for n > 0)")
print("\nCall counts:")

for n in range(1, 11):
    calls = count_calls_func2(n)
    print(f"  T({n}) = {calls}")


# Performance demonstration
print("\n" + "="*70)
print("PERFORMANCE DEMONSTRATION")
print("="*70)

import time

print("\nFunction 1 Performance:")
print("-" * 70)
print(f"{'n':<8} {'Calls':<10} {'Output':<10} {'Time (ms)':<15}")
print("-" * 70)

for n in range(1, 13):
    analyzer = RecurrenceAnalyzer()
    
    start = time.time()
    myfunction1(n, 0, analyzer)
    elapsed = (time.time() - start) * 1000
    
    print(f"{n:<8} {analyzer.call_count:<10} {len(analyzer.output_lines):<10} {elapsed:<15.4f}")

print("\n\nFunction 2 Performance:")
print("-" * 70)
print(f"{'n':<8} {'Calls':<10} {'Output':<10} {'Time (ms)':<15}")
print("-" * 70)

for n in range(1, 1001, 100):
    analyzer = RecurrenceAnalyzer()
    
    start = time.time()
    myfunction2(n, 0, analyzer)
    elapsed = (time.time() - start) * 1000
    
    print(f"{n:<8} {analyzer.call_count:<10} {len(analyzer.output_lines):<10} {elapsed:<15.4f}")


# Example execution
print("\n" + "="*70)
print("EXAMPLE EXECUTION")
print("="*70)

print("\nExecuting myfunction1(4):")
print("-" * 70)
myfunction1(4)

print("\nExecuting myfunction2(5):")
print("-" * 70)
myfunction2(5)


# Recurrence solutions
print("\n" + "="*70)
print("RECURRENCE SOLUTIONS USING MASTER THEOREM")
print("="*70)

print("\nMyFunction1: T(n) = (n+1) + T(n/2) + T(n/3)")
print("-" * 70)
print("Form: T(n) = f(n) + T(n/2) + T(n/3)")
print("Where f(n) = n+1")
print("\nUsing substitution method:")
print("  T(n) = (n+1) + T(n/2) + T(n/3)")
print("  T(n) = (n+1) + (n/2 + 1) + (n/3 + 1) + T(n/4) + T(n/6) + ...")
print("  ≈ n(1 + 1/2 + 1/3 + 1/4 + 1/6 + ...)")
print("  ≈ O(n)")
print("\nTime Complexity: O(n)")

print("\n\nMyFunction2: T(n) = 1 + T(n-1)")
print("-" * 70)
print("This is a simple linear recurrence:")
print("  T(n) = 1 + T(n-1)")
print("       = 1 + 1 + T(n-2)")
print("       = 2 + T(n-2)")
print("       = ... (expanding n-1 times)")
print("       = n-1 + T(1)")
print("       = n-1")
print("\nTime Complexity: O(n)")
print("Space Complexity: O(n) - recursion stack depth")