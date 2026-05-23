# Program to solve electrical circuits

import math
from enum import Enum

class ComponentType(Enum):
    RESISTOR = "Resistor"
    CAPACITOR = "Capacitor"
    INDUCTOR = "Inductor"
    VOLTAGE_SOURCE = "Voltage Source"
    CURRENT_SOURCE = "Current Source"


class Component:
    """Represents an electrical component"""
    
    def __init__(self, component_type, name, value, unit=""):
        self.type = component_type
        self.name = name
        self.value = value
        self.unit = unit
    
    def __repr__(self):
        return f"{self.name} ({self.type.value}): {self.value} {self.unit}"


class CircuitAnalyzer:
    """Analyzes electrical circuits"""
    
    def __init__(self):
        self.components = []
        self.connections = []
    
    def add_component(self, component):
        """Add component to circuit"""
        self.components.append(component)
    
    def add_connection(self, component1, component2):
        """Add connection between components"""
        self.connections.append((component1, component2))
    
    # Resistor calculations
    def resistors_in_series(self, *resistances):
        """Calculate total resistance for resistors in series"""
        total = sum(resistances)
        return total
    
    def resistors_in_parallel(self, *resistances):
        """Calculate total resistance for resistors in parallel"""
        if len(resistances) == 0:
            return 0
        
        reciprocal_sum = sum(1/r for r in resistances if r != 0)
        
        if reciprocal_sum == 0:
            return 0
        
        total = 1 / reciprocal_sum
        return total
    
    # Capacitor calculations
    def capacitors_in_series(self, *capacitances):
        """Calculate total capacitance for capacitors in series"""
        if len(capacitances) == 0:
            return 0
        
        reciprocal_sum = sum(1/c for c in capacitances if c != 0)
        
        if reciprocal_sum == 0:
            return 0
        
        total = 1 / reciprocal_sum
        return total
    
    def capacitors_in_parallel(self, *capacitances):
        """Calculate total capacitance for capacitors in parallel"""
        total = sum(capacitances)
        return total
    
    # Inductor calculations
    def inductors_in_series(self, *inductances):
        """Calculate total inductance for inductors in series"""
        total = sum(inductances)
        return total
    
    def inductors_in_parallel(self, *inductances):
        """Calculate total inductance for inductors in parallel"""
        if len(inductances) == 0:
            return 0
        
        reciprocal_sum = sum(1/l for l in inductances if l != 0)
        
        if reciprocal_sum == 0:
            return 0
        
        total = 1 / reciprocal_sum
        return total
    
    # Ohm's Law
    def calculate_voltage(self, current, resistance):
        """V = I × R"""
        return current * resistance
    
    def calculate_current(self, voltage, resistance):
        """I = V / R"""
        if resistance == 0:
            return float('inf')
        return voltage / resistance
    
    def calculate_resistance(self, voltage, current):
        """R = V / I"""
        if current == 0:
            return float('inf')
        return voltage / current
    
    # Power calculations
    def calculate_power_voltage_current(self, voltage, current):
        """P = V × I"""
        return voltage * current
    
    def calculate_power_voltage_resistance(self, voltage, resistance):
        """P = V² / R"""
        if resistance == 0:
            return 0
        return (voltage ** 2) / resistance
    
    def calculate_power_current_resistance(self, current, resistance):
        """P = I² × R"""
        return (current ** 2) * resistance
    
    # AC Circuit calculations
    def calculate_impedance(self, resistance, reactance):
        """Z = √(R² + X²)"""
        z = math.sqrt(resistance**2 + reactance**2)
        return z
    
    def calculate_phase_angle(self, resistance, reactance):
        """φ = arctan(X / R) in degrees"""
        if resistance == 0:
            return 90 if reactance > 0 else -90
        
        angle_rad = math.atan(reactance / resistance)
        angle_deg = math.degrees(angle_rad)
        return angle_deg
    
    def calculate_inductive_reactance(self, frequency, inductance):
        """XL = 2πfL"""
        xl = 2 * math.pi * frequency * inductance
        return xl
    
    def calculate_capacitive_reactance(self, frequency, capacitance):
        """XC = 1 / (2πfC)"""
        if capacitance == 0:
            return float('inf')
        xc = 1 / (2 * math.pi * frequency * capacitance)
        return xc
    
    # Display circuit information
    def display_components(self):
        """Display all components in circuit"""
        print("\nCircuit Components:")
        print("-" * 70)
        for i, component in enumerate(self.components, 1):
            print(f"{i}. {component}")
    
    def display_all_calculations(self):
        """Display summary of circuit"""
        print("\nCircuit Summary:")
        print("=" * 70)
        self.display_components()


# Main program
print("="*70)
print("ELECTRICAL CIRCUIT SOLVER")
print("="*70)

analyzer = CircuitAnalyzer()

# Menu
while True:
    print("\n" + "="*70)
    print("CIRCUIT SOLVER MENU")
    print("="*70)
    print("\n1. Solve DC Circuit (Resistors)")
    print("2. Solve AC Circuit (With Reactance)")
    print("3. Calculate Power")
    print("4. Series/Parallel Component Combinations")
    print("5. View Circuit Components")
    print("6. Exit")
    
    choice = input("\nEnter your choice (1-6): ")
    
    # DC Circuit - Resistors
    if choice == "1":
        print("\n" + "="*70)
        print("DC CIRCUIT SOLVER - RESISTORS")
        print("="*70)
        
        print("\nChoose calculation type:")
        print("1. Calculate current (using Ohm's Law: I = V/R)")
        print("2. Calculate voltage (using Ohm's Law: V = I×R)")
        print("3. Calculate resistance (using Ohm's Law: R = V/I)")
        print("4. Series resistors equivalent")
        print("5. Parallel resistors equivalent")
        
        sub_choice = input("\nEnter your choice: ")
        
        if sub_choice == "1":
            V = float(input("Enter voltage (V): "))
            R = float(input("Enter resistance (Ω): "))
            I = analyzer.calculate_current(V, R)
            
            print(f"\n--- Results ---")
            print(f"Voltage: {V} V")
            print(f"Resistance: {R} Ω")
            print(f"Current: {I:.4f} A")
            
            component = Component(ComponentType.RESISTOR, f"R{len(analyzer.components)+1}", R, "Ω")
            analyzer.add_component(component)
        
        elif sub_choice == "2":
            I = float(input("Enter current (A): "))
            R = float(input("Enter resistance (Ω): "))
            V = analyzer.calculate_voltage(I, R)
            
            print(f"\n--- Results ---")
            print(f"Current: {I} A")
            print(f"Resistance: {R} Ω")
            print(f"Voltage: {V:.4f} V")
            
            component = Component(ComponentType.RESISTOR, f"R{len(analyzer.components)+1}", R, "Ω")
            analyzer.add_component(component)
        
        elif sub_choice == "3":
            V = float(input("Enter voltage (V): "))
            I = float(input("Enter current (A): "))
            R = analyzer.calculate_resistance(V, I)
            
            print(f"\n--- Results ---")
            print(f"Voltage: {V} V")
            print(f"Current: {I} A")
            print(f"Resistance: {R:.4f} Ω")
            
            component = Component(ComponentType.RESISTOR, f"R{len(analyzer.components)+1}", R, "Ω")
            analyzer.add_component(component)
        
        elif sub_choice == "4":
            print("\nEnter resistances for series combination (enter 0 to finish):")
            resistances = []
            count = 1
            
            while True:
                r = float(input(f"Resistor {count} (Ω): "))
                if r == 0:
                    break
                resistances.append(r)
                count += 1
            
            if resistances:
                total = analyzer.resistors_in_series(*resistances)
                
                print(f"\n--- Results ---")
                print(f"Resistors: {resistances}")
                print(f"Total Resistance (Series): {total:.4f} Ω")
        
        elif sub_choice == "5":
            print("\nEnter resistances for parallel combination (enter 0 to finish):")
            resistances = []
            count = 1
            
            while True:
                r = float(input(f"Resistor {count} (Ω): "))
                if r == 0:
                    break
                resistances.append(r)
                count += 1
            
            if resistances:
                total = analyzer.resistors_in_parallel(*resistances)
                
                print(f"\n--- Results ---")
                print(f"Resistors: {resistances}")
                print(f"Total Resistance (Parallel): {total:.4f} Ω")
    
    # AC Circuit
    elif choice == "2":
        print("\n" + "="*70)
        print("AC CIRCUIT SOLVER")
        print("="*70)
        
        print("\nChoose calculation type:")
        print("1. Calculate Inductive Reactance (XL = 2πfL)")
        print("2. Calculate Capacitive Reactance (XC = 1/(2πfC))")
        print("3. Calculate Impedance (Z = √(R² + X²))")
        print("4. Calculate Phase Angle (φ = arctan(X/R))")
        
        sub_choice = input("\nEnter your choice: ")
        
        if sub_choice == "1":
            f = float(input("Enter frequency (Hz): "))
            L = float(input("Enter inductance (H): "))
            XL = analyzer.calculate_inductive_reactance(f, L)
            
            print(f"\n--- Results ---")
            print(f"Frequency: {f} Hz")
            print(f"Inductance: {L} H")
            print(f"Inductive Reactance (XL): {XL:.4f} Ω")
        
        elif sub_choice == "2":
            f = float(input("Enter frequency (Hz): "))
            C = float(input("Enter capacitance (F): "))
            XC = analyzer.calculate_capacitive_reactance(f, C)
            
            print(f"\n--- Results ---")
            print(f"Frequency: {f} Hz")
            print(f"Capacitance: {C} F")
            print(f"Capacitive Reactance (XC): {XC:.4f} Ω")
        
        elif sub_choice == "3":
            R = float(input("Enter resistance (Ω): "))
            X = float(input("Enter reactance (Ω): "))
            Z = analyzer.calculate_impedance(R, X)
            
            print(f"\n--- Results ---")
            print(f"Resistance: {R} Ω")
            print(f"Reactance: {X} Ω")
            print(f"Impedance (Z): {Z:.4f} Ω")
        
        elif sub_choice == "4":
            R = float(input("Enter resistance (Ω): "))
            X = float(input("Enter reactance (Ω): "))
            phi = analyzer.calculate_phase_angle(R, X)
            
            print(f"\n--- Results ---")
            print(f"Resistance: {R} Ω")
            print(f"Reactance: {X} Ω")
            print(f"Phase Angle (φ): {phi:.4f}°")
    
    # Power calculations
    elif choice == "3":
        print("\n" + "="*70)
        print("POWER CALCULATION")
        print("="*70)
        
        print("\nChoose calculation type:")
        print("1. Calculate Power (P = V × I)")
        print("2. Calculate Power (P = V²/R)")
        print("3. Calculate Power (P = I²R)")
        
        sub_choice = input("\nEnter your choice: ")
        
        if sub_choice == "1":
            V = float(input("Enter voltage (V): "))
            I = float(input("Enter current (A): "))
            P = analyzer.calculate_power_voltage_current(V, I)
            
            print(f"\n--- Results ---")
            print(f"Voltage: {V} V")
            print(f"Current: {I} A")
            print(f"Power: {P:.4f} W")
        
        elif sub_choice == "2":
            V = float(input("Enter voltage (V): "))
            R = float(input("Enter resistance (Ω): "))
            P = analyzer.calculate_power_voltage_resistance(V, R)
            
            print(f"\n--- Results ---")
            print(f"Voltage: {V} V")
            print(f"Resistance: {R} Ω")
            print(f"Power: {P:.4f} W")
        
        elif sub_choice == "3":
            I = float(input("Enter current (A): "))
            R = float(input("Enter resistance (Ω): "))
            P = analyzer.calculate_power_current_resistance(I, R)
            
            print(f"\n--- Results ---")
            print(f"Current: {I} A")
            print(f"Resistance: {R} Ω")
            print(f"Power: {P:.4f} W")
    
    # Series/Parallel combinations
    elif choice == "4":
        print("\n" + "="*70)
        print("SERIES/PARALLEL COMPONENT COMBINATIONS")
        print("="*70)
        
        print("\nChoose component type:")
        print("1. Resistors")
        print("2. Capacitors")
        print("3. Inductors")
        
        component_choice = input("\nEnter choice: ")
        
        print("\nChoose connection type:")
        print("1. Series")
        print("2. Parallel")
        
        connection_choice = input("\nEnter choice: ")
        
        print("\nEnter values (enter 0 to finish):")
        values = []
        count = 1
        
        while True:
            val = float(input(f"Value {count}: "))
            if val == 0:
                break
            values.append(val)
            count += 1
        
        if values:
            if component_choice == "1":  # Resistors
                if connection_choice == "1":
                    result = analyzer.resistors_in_series(*values)
                    print(f"\nTotal Resistance (Series): {result:.4f} Ω")
                else:
                    result = analyzer.resistors_in_parallel(*values)
                    print(f"\nTotal Resistance (Parallel): {result:.4f} Ω")
            
            elif component_choice == "2":  # Capacitors
                if connection_choice == "1":
                    result = analyzer.capacitors_in_series(*values)
                    print(f"\nTotal Capacitance (Series): {result:.4f} F")
                else:
                    result = analyzer.capacitors_in_parallel(*values)
                    print(f"\nTotal Capacitance (Parallel): {result:.4f} F")
            
            elif component_choice == "3":  # Inductors
                if connection_choice == "1":
                    result = analyzer.inductors_in_series(*values)
                    print(f"\nTotal Inductance (Series): {result:.4f} H")
                else:
                    result = analyzer.inductors_in_parallel(*values)
                    print(f"\nTotal Inductance (Parallel): {result:.4f} H")
    
    # View components
    elif choice == "5":
        analyzer.display_all_calculations()
    
    # Exit
    elif choice == "6":
        print("\nThank you for using Circuit Solver!")
        break
    
    else:
        print("\nInvalid choice! Please try again.")


# Example demonstration
print("\n" + "="*70)
print("EXAMPLE CIRCUIT PROBLEMS")
print("="*70)

print("\n1. DC CIRCUIT EXAMPLE")
print("-" * 70)
print("Given: Voltage = 12V, Resistance = 4Ω")

example_analyzer = CircuitAnalyzer()
V = 12
R = 4
I = example_analyzer.calculate_current(V, R)
P = example_analyzer.calculate_power_voltage_current(V, I)

print(f"Find: Current and Power")
print(f"\nSolution:")
print(f"Using Ohm's Law: I = V/R")
print(f"I = {V}/{R} = {I} A")
print(f"\nUsing Power formula: P = V × I")
print(f"P = {V} × {I} = {P} W")

print("\n2. AC CIRCUIT EXAMPLE")
print("-" * 70)
print("Given: R = 10Ω, f = 50Hz, L = 0.1H")

f = 50
L = 0.1
R = 10
XL = example_analyzer.calculate_inductive_reactance(f, L)
Z = example_analyzer.calculate_impedance(R, XL)
phi = example_analyzer.calculate_phase_angle(R, XL)

print(f"Find: Inductive Reactance, Impedance, Phase Angle")
print(f"\nSolution:")
print(f"XL = 2πfL = 2π × {f} × {L} = {XL:.4f}Ω")
print(f"Z = √(R² + XL²) = √({R}² + {XL:.4f}²) = {Z:.4f}Ω")
print(f"φ = arctan(XL/R) = arctan({XL:.4f}/{R}) = {phi:.4f}°")

print("\n3. SERIES RESISTORS EXAMPLE")
print("-" * 70)
print("Given: R1 = 10Ω, R2 = 15Ω, R3 = 25Ω")

resistances = [10, 15, 25]
total_series = example_analyzer.resistors_in_series(*resistances)

print(f"Find: Total Resistance (Series)")
print(f"\nSolution:")
print(f"R_total = R1 + R2 + R3")
print(f"R_total = {resistances[0]} + {resistances[1]} + {resistances[2]} = {total_series}Ω")

print("\n4. PARALLEL RESISTORS EXAMPLE")
print("-" * 70)
print("Given: R1 = 10Ω, R2 = 15Ω, R3 = 30Ω")

resistances = [10, 15, 30]
total_parallel = example_analyzer.resistors_in_parallel(*resistances)

print(f"Find: Total Resistance (Parallel)")
print(f"\nSolution:")
print(f"1/R_total = 1/R1 + 1/R2 + 1/R3")
print(f"1/R_total = 1/{resistances[0]} + 1/{resistances[1]} + 1/{resistances[2]}")
print(f"1/R_total = {1/resistances[0]:.4f} + {1/resistances[1]:.4f} + {1/resistances[2]:.4f}")
print(f"R_total = {total_parallel:.4f}Ω")