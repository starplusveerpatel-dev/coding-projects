# Polygon Area Calculator
# Calculates area of various polygons with different methods

import math
from abc import ABC, abstractmethod

class Polygon(ABC):
    """Abstract base class for all polygons"""
    
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def calculate_area(self):
        """Calculate area of polygon"""
        pass
    
    @abstractmethod
    def calculate_perimeter(self):
        """Calculate perimeter of polygon"""
        pass
    
    @abstractmethod
    def display_info(self):
        """Display polygon information"""
        pass


# ============= TRIANGLE =============

class Triangle(Polygon):
    """Triangle polygon"""
    
    def __init__(self, side_a=0, side_b=0, side_c=0, base=0, height=0):
        super().__init__("Triangle")
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
        self.base = base
        self.height = height
    
    def calculate_area_heron(self):
        """
        Calculate area using Heron's formula
        s = (a + b + c) / 2
        Area = √(s(s-a)(s-b)(s-c))
        """
        if self.side_a <= 0 or self.side_b <= 0 or self.side_c <= 0:
            return 0
        
        # Check triangle inequality
        if (self.side_a + self.side_b <= self.side_c or
            self.side_b + self.side_c <= self.side_a or
            self.side_c + self.side_a <= self.side_b):
            return -1  # Invalid triangle
        
        s = (self.side_a + self.side_b + self.side_c) / 2
        area = math.sqrt(s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c))
        return area
    
    def calculate_area_base_height(self):
        """
        Calculate area using base and height
        Area = (1/2) × base × height
        """
        if self.base <= 0 or self.height <= 0:
            return 0
        
        area = 0.5 * self.base * self.height
        return area
    
    def calculate_area(self):
        """Calculate area (prefers Heron's formula)"""
        if self.side_a > 0 and self.side_b > 0 and self.side_c > 0:
            return self.calculate_area_heron()
        elif self.base > 0 and self.height > 0:
            return self.calculate_area_base_height()
        return 0
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if self.side_a > 0 and self.side_b > 0 and self.side_c > 0:
            return self.side_a + self.side_b + self.side_c
        return 0
    
    def display_info(self):
        """Display triangle information"""
        info = f"""
TRIANGLE INFORMATION
{'='*50}
Type: Right-angled, Isosceles, Equilateral, or Scalene
        """
        
        if self.side_a > 0 and self.side_b > 0 and self.side_c > 0:
            area = self.calculate_area_heron()
            perimeter = self.calculate_perimeter()
            
            # Determine type
            if self.side_a == self.side_b == self.side_c:
                type_triangle = "Equilateral"
            elif self.side_a == self.side_b or self.side_b == self.side_c or self.side_c == self.side_a:
                type_triangle = "Isosceles"
            else:
                type_triangle = "Scalene"
            
            # Check if right triangle
            sides = sorted([self.side_a, self.side_b, self.side_c])
            if abs(sides[0]**2 + sides[1]**2 - sides[2]**2) < 0.0001:
                type_triangle += " (Right-angled)"
            
            info += f"""
Sides: a={self.side_a}, b={self.side_b}, c={self.side_c}
Type: {type_triangle}
Area: {area:.2f} square units (Heron's Formula)
Perimeter: {perimeter:.2f} units
{'='*50}
            """
        
        elif self.base > 0 and self.height > 0:
            area = self.calculate_area_base_height()
            info += f"""
Base: {self.base}
Height: {self.height}
Area: {area:.2f} square units (Base × Height / 2)
{'='*50}
            """
        
        return info


# ============= SQUARE =============

class Square(Polygon):
    """Square polygon"""
    
    def __init__(self, side=0):
        super().__init__("Square")
        self.side = side
    
    def calculate_area(self):
        """
        Calculate area of square
        Area = side²
        """
        if self.side <= 0:
            return 0
        return self.side ** 2
    
    def calculate_perimeter(self):
        """Calculate perimeter of square"""
        if self.side <= 0:
            return 0
        return 4 * self.side
    
    def calculate_diagonal(self):
        """Calculate diagonal of square"""
        if self.side <= 0:
            return 0
        return self.side * math.sqrt(2)
    
    def display_info(self):
        """Display square information"""
        if self.side <= 0:
            return "Invalid square dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter()
        diagonal = self.calculate_diagonal()
        
        info = f"""
SQUARE INFORMATION
{'='*50}
Side: {self.side}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
Diagonal: {diagonal:.2f} units
{'='*50}
        """
        return info


# ============= RECTANGLE =============

class Rectangle(Polygon):
    """Rectangle polygon"""
    
    def __init__(self, length=0, width=0):
        super().__init__("Rectangle")
        self.length = length
        self.width = width
    
    def calculate_area(self):
        """
        Calculate area of rectangle
        Area = length × width
        """
        if self.length <= 0 or self.width <= 0:
            return 0
        return self.length * self.width
    
    def calculate_perimeter(self):
        """Calculate perimeter of rectangle"""
        if self.length <= 0 or self.width <= 0:
            return 0
        return 2 * (self.length + self.width)
    
    def calculate_diagonal(self):
        """Calculate diagonal of rectangle"""
        if self.length <= 0 or self.width <= 0:
            return 0
        return math.sqrt(self.length**2 + self.width**2)
    
    def display_info(self):
        """Display rectangle information"""
        if self.length <= 0 or self.width <= 0:
            return "Invalid rectangle dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter()
        diagonal = self.calculate_diagonal()
        
        info = f"""
RECTANGLE INFORMATION
{'='*50}
Length: {self.length}
Width: {self.width}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
Diagonal: {diagonal:.2f} units
{'='*50}
        """
        return info


# ============= CIRCLE =============

class Circle(Polygon):
    """Circle polygon"""
    
    def __init__(self, radius=0):
        super().__init__("Circle")
        self.radius = radius
    
    def calculate_area(self):
        """
        Calculate area of circle
        Area = π × r²
        """
        if self.radius <= 0:
            return 0
        return math.pi * self.radius ** 2
    
    def calculate_perimeter(self):
        """
        Calculate circumference of circle
        Circumference = 2 × π × r
        """
        if self.radius <= 0:
            return 0
        return 2 * math.pi * self.radius
    
    def calculate_diameter(self):
        """Calculate diameter"""
        if self.radius <= 0:
            return 0
        return 2 * self.radius
    
    def display_info(self):
        """Display circle information"""
        if self.radius <= 0:
            return "Invalid circle dimensions"
        
        area = self.calculate_area()
        circumference = self.calculate_perimeter()
        diameter = self.calculate_diameter()
        
        info = f"""
CIRCLE INFORMATION
{'='*50}
Radius: {self.radius}
Diameter: {diameter:.2f}
Area: {area:.2f} square units
Circumference: {circumference:.2f} units
{'='*50}
        """
        return info


# ============= ELLIPSE =============

class Ellipse(Polygon):
    """Ellipse polygon"""
    
    def __init__(self, major_axis=0, minor_axis=0):
        super().__init__("Ellipse")
        self.major_axis = major_axis  # Semi-major axis (a)
        self.minor_axis = minor_axis  # Semi-minor axis (b)
    
    def calculate_area(self):
        """
        Calculate area of ellipse
        Area = π × a × b
        """
        if self.major_axis <= 0 or self.minor_axis <= 0:
            return 0
        return math.pi * self.major_axis * self.minor_axis
    
    def calculate_perimeter(self):
        """
        Calculate perimeter of ellipse (Ramanujan's approximation)
        P ≈ π(a + b)(1 + 3h/(10 + √(4 - 3h)))
        where h = (a-b)²/(a+b)²
        """
        if self.major_axis <= 0 or self.minor_axis <= 0:
            return 0
        
        a = self.major_axis
        b = self.minor_axis
        h = ((a - b) ** 2) / ((a + b) ** 2)
        perimeter = math.pi * (a + b) * (1 + (3 * h) / (10 + math.sqrt(4 - 3 * h)))
        return perimeter
    
    def display_info(self):
        """Display ellipse information"""
        if self.major_axis <= 0 or self.minor_axis <= 0:
            return "Invalid ellipse dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter()
        
        info = f"""
ELLIPSE INFORMATION
{'='*50}
Semi-major axis (a): {self.major_axis}
Semi-minor axis (b): {self.minor_axis}
Major axis: {2 * self.major_axis}
Minor axis: {2 * self.minor_axis}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
{'='*50}
        """
        return info


# ============= PENTAGON =============

class Pentagon(Polygon):
    """Regular Pentagon polygon"""
    
    def __init__(self, side=0):
        super().__init__("Pentagon")
        self.side = side
    
    def calculate_area(self):
        """
        Calculate area of regular pentagon
        Area = (√25 + 10√5) / 4 × s²
        Or: Area = (s² × √(25 + 10√5)) / 4
        """
        if self.side <= 0:
            return 0
        
        # Simpler formula: Area = (1/4) × √(25 + 10√5) × s²
        coefficient = math.sqrt(25 + 10 * math.sqrt(5)) / 4
        area = coefficient * self.side ** 2
        return area
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if self.side <= 0:
            return 0
        return 5 * self.side
    
    def calculate_apothem(self):
        """Calculate apothem (distance from center to midpoint of side)"""
        if self.side <= 0:
            return 0
        apothem = self.side / (2 * math.tan(math.pi / 5))
        return apothem
    
    def display_info(self):
        """Display pentagon information"""
        if self.side <= 0:
            return "Invalid pentagon dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter()
        apothem = self.calculate_apothem()
        
        info = f"""
PENTAGON INFORMATION
{'='*50}
Side: {self.side}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
Apothem: {apothem:.2f} units
{'='*50}
        """
        return info


# ============= HEXAGON =============

class Hexagon(Polygon):
    """Regular Hexagon polygon"""
    
    def __init__(self, side=0):
        super().__init__("Hexagon")
        self.side = side
    
    def calculate_area(self):
        """
        Calculate area of regular hexagon
        Area = (3√3 / 2) × s²
        """
        if self.side <= 0:
            return 0
        
        area = (3 * math.sqrt(3) / 2) * self.side ** 2
        return area
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if self.side <= 0:
            return 0
        return 6 * self.side
    
    def calculate_apothem(self):
        """Calculate apothem"""
        if self.side <= 0:
            return 0
        apothem = (math.sqrt(3) / 2) * self.side
        return apothem
    
    def display_info(self):
        """Display hexagon information"""
        if self.side <= 0:
            return "Invalid hexagon dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter()
        apothem = self.calculate_apothem()
        
        info = f"""
HEXAGON INFORMATION
{'='*50}
Side: {self.side}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
Apothem: {apothem:.2f} units
{'='*50}
        """
        return info


# ============= PARALLELOGRAM =============

class Parallelogram(Polygon):
    """Parallelogram polygon"""
    
    def __init__(self, base=0, height=0, side=0):
        super().__init__("Parallelogram")
        self.base = base
        self.height = height
        self.side = side  # Adjacent side
    
    def calculate_area(self):
        """
        Calculate area of parallelogram
        Area = base × height
        """
        if self.base <= 0 or self.height <= 0:
            return 0
        return self.base * self.height
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if self.base <= 0 or self.side <= 0:
            return 0
        return 2 * (self.base + self.side)
    
    def display_info(self):
        """Display parallelogram information"""
        if self.base <= 0 or self.height <= 0:
            return "Invalid parallelogram dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter() if self.side > 0 else 0
        
        info = f"""
PARALLELOGRAM INFORMATION
{'='*50}
Base: {self.base}
Height: {self.height}
Side: {self.side if self.side > 0 else 'Not specified'}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
{'='*50}
        """
        return info


# ============= TRAPEZOID =============

class Trapezoid(Polygon):
    """Trapezoid polygon"""
    
    def __init__(self, base1=0, base2=0, height=0, side1=0, side2=0):
        super().__init__("Trapezoid")
        self.base1 = base1  # First parallel side
        self.base2 = base2  # Second parallel side
        self.height = height
        self.side1 = side1  # Non-parallel side 1
        self.side2 = side2  # Non-parallel side 2
    
    def calculate_area(self):
        """
        Calculate area of trapezoid
        Area = ((base1 + base2) / 2) × height
        """
        if self.base1 <= 0 or self.base2 <= 0 or self.height <= 0:
            return 0
        return ((self.base1 + self.base2) / 2) * self.height
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if (self.base1 <= 0 or self.base2 <= 0 or 
            self.side1 <= 0 or self.side2 <= 0):
            return 0
        return self.base1 + self.base2 + self.side1 + self.side2
    
    def calculate_midline(self):
        """Calculate midline (average of bases)"""
        if self.base1 <= 0 or self.base2 <= 0:
            return 0
        return (self.base1 + self.base2) / 2
    
    def display_info(self):
        """Display trapezoid information"""
        if self.base1 <= 0 or self.base2 <= 0 or self.height <= 0:
            return "Invalid trapezoid dimensions"
        
        area = self.calculate_area()
        perimeter = self.calculate_perimeter() if (self.side1 > 0 and self.side2 > 0) else 0
        midline = self.calculate_midline()
        
        info = f"""
TRAPEZOID INFORMATION
{'='*50}
Base 1: {self.base1}
Base 2: {self.base2}
Height: {self.height}
Side 1: {self.side1 if self.side1 > 0 else 'Not specified'}
Side 2: {self.side2 if self.side2 > 0 else 'Not specified'}
Midline: {midline:.2f}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
{'='*50}
        """
        return info


# ============= RHOMBUS =============

class Rhombus(Polygon):
    """Rhombus polygon"""
    
    def __init__(self, side=0, diagonal1=0, diagonal2=0):
        super().__init__("Rhombus")
        self.side = side
        self.diagonal1 = diagonal1
        self.diagonal2 = diagonal2
    
    def calculate_area_diagonals(self):
        """
        Calculate area using diagonals
        Area = (d1 × d2) / 2
        """
        if self.diagonal1 <= 0 or self.diagonal2 <= 0:
            return 0
        return (self.diagonal1 * self.diagonal2) / 2
    
    def calculate_area_side_angle(self, angle_degrees):
        """
        Calculate area using side and angle
        Area = s² × sin(angle)
        """
        if self.side <= 0:
            return 0
        angle_radians = math.radians(angle_degrees)
        return self.side ** 2 * math.sin(angle_radians)
    
    def calculate_area(self):
        """Calculate area (prefers diagonals)"""
        if self.diagonal1 > 0 and self.diagonal2 > 0:
            return self.calculate_area_diagonals()
        return 0
    
    def calculate_perimeter(self):
        """Calculate perimeter"""
        if self.side <= 0:
            return 0
        return 4 * self.side
    
    def display_info(self):
        """Display rhombus information"""
        if self.diagonal1 <= 0 or self.diagonal2 <= 0:
            return "Invalid rhombus dimensions"
        
        area = self.calculate_area()
        
        # Calculate side from diagonals
        side_calc = math.sqrt((self.diagonal1/2)**2 + (self.diagonal2/2)**2)
        perimeter = 4 * side_calc
        
        info = f"""
RHOMBUS INFORMATION
{'='*50}
Diagonal 1: {self.diagonal1}
Diagonal 2: {self.diagonal2}
Side (calculated): {side_calc:.2f}
Area: {area:.2f} square units
Perimeter: {perimeter:.2f} units
{'='*50}
        """
        return info


# ============= MAIN MENU INTERFACE =============

def display_main_menu():
    """Display main menu"""
    print("\n" + "="*70)
    print("POLYGON AREA CALCULATOR")
    print("="*70)
    print("\n1.  Triangle")
    print("2.  Square")
    print("3.  Rectangle")
    print("4.  Circle")
    print("5.  Ellipse")
    print("6.  Pentagon")
    print("7.  Hexagon")
    print("8.  Parallelogram")
    print("9.  Trapezoid")
    print("10. Rhombus")
    print("11. Compare Polygons")
    print("12. Exit")
    print("="*70)


def input_triangle():
    """Input triangle dimensions"""
    print("\nChoose method:")
    print("1. Using three sides (Heron's Formula)")
    print("2. Using base and height")
    
    method = input("Enter method (1 or 2): ").strip()
    
    if method == '1':
        try:
            a = float(input("Enter side a: "))
            b = float(input("Enter side b: "))
            c = float(input("Enter side c: "))
            return Triangle(side_a=a, side_b=b, side_c=c)
        except ValueError:
            print("✗ Invalid input!")
            return None
    
    elif method == '2':
        try:
            base = float(input("Enter base: "))
            height = float(input("Enter height: "))
            return Triangle(base=base, height=height)
        except ValueError:
            print("✗ Invalid input!")
            return None
    
    else:
        print("✗ Invalid choice!")
        return None


def input_square():
    """Input square dimensions"""
    try:
        side = float(input("Enter side length: "))
        return Square(side=side)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_rectangle():
    """Input rectangle dimensions"""
    try:
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        return Rectangle(length=length, width=width)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_circle():
    """Input circle dimensions"""
    try:
        radius = float(input("Enter radius: "))
        return Circle(radius=radius)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_ellipse():
    """Input ellipse dimensions"""
    try:
        a = float(input("Enter semi-major axis (a): "))
        b = float(input("Enter semi-minor axis (b): "))
        return Ellipse(major_axis=a, minor_axis=b)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_pentagon():
    """Input pentagon dimensions"""
    try:
        side = float(input("Enter side length: "))
        return Pentagon(side=side)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_hexagon():
    """Input hexagon dimensions"""
    try:
        side = float(input("Enter side length: "))
        return Hexagon(side=side)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_parallelogram():
    """Input parallelogram dimensions"""
    try:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        side = float(input("Enter adjacent side: "))
        return Parallelogram(base=base, height=height, side=side)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_trapezoid():
    """Input trapezoid dimensions"""
    try:
        base1 = float(input("Enter first parallel side (base 1): "))
        base2 = float(input("Enter second parallel side (base 2): "))
        height = float(input("Enter height: "))
        side1 = float(input("Enter non-parallel side 1: "))
        side2 = float(input("Enter non-parallel side 2: "))
        return Trapezoid(base1=base1, base2=base2, height=height, 
                        side1=side1, side2=side2)
    except ValueError:
        print("✗ Invalid input!")
        return None


def input_rhombus():
    """Input rhombus dimensions"""
    try:
        d1 = float(input("Enter diagonal 1: "))
        d2 = float(input("Enter diagonal 2: "))
        side = float(input("Enter side: "))
        return Rhombus(side=side, diagonal1=d1, diagonal2=d2)
    except ValueError:
        print("✗ Invalid input!")
        return None


def display_polygon_info(polygon):
    """Display polygon information"""
    print("\n" + polygon.display_info())


def compare_polygons(polygons):
    """Compare multiple polygons"""
    if not polygons:
        print("\n✗ No polygons to compare!")
        return
    
    print("\n" + "="*70)
    print("POLYGON COMPARISON")
    print("="*70)
    print(f"\n{'Polygon':<20} {'Area':<20} {'Perimeter':<20}")
    print("-"*70)
    
    for polygon in polygons:
        area = polygon.calculate_area()
        perimeter = polygon.calculate_perimeter()
        print(f"{polygon.name:<20} {area:<20.2f} {perimeter:<20.2f}")
    
    print("="*70)
    
    # Find largest area
    areas = [(p.name, p.calculate_area()) for p in polygons]
    largest = max(areas, key=lambda x: x[1])
    print(f"\n✓ Largest polygon by area: {largest[0]} ({largest[1]:.2f} square units)")


# ============= MAIN PROGRAM =============

def main():
    """Main program"""
    polygons = []
    
    while True:
        display_main_menu()
        
        try:
            choice = input("\nEnter your choice (1-12): ").strip()
            
            if choice == '1':
                polygon = input_triangle()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '2':
                polygon = input_square()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '3':
                polygon = input_rectangle()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '4':
                polygon = input_circle()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '5':
                polygon = input_ellipse()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '6':
                polygon = input_pentagon()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '7':
                polygon = input_hexagon()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '8':
                polygon = input_parallelogram()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '9':
                polygon = input_trapezoid()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '10':
                polygon = input_rhombus()
                if polygon:
                    polygons.append(polygon)
                    display_polygon_info(polygon)
            
            elif choice == '11':
                compare_polygons(polygons)
            
            elif choice == '12':
                print("\n✓ Thank you for using Polygon Area Calculator!")
                break
            
            else:
                print("\n✗ Invalid choice!")
        
        except KeyboardInterrupt:
            print("\n\n✓ Program terminated!")
            break
        except Exception as e:
            print(f"\n✗ Error: {str(e)}")


# Run the program
if __name__ == "__main__":
    main()