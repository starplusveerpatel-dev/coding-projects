# Polygon Drawing Program using Turtle Graphics
# Creates Triangle, Rectangle, and Hexagon with Colors and Animation

import turtle
import math
from abc import ABC, abstractmethod
from enum import Enum
import time

class Color(Enum):
    """Color definitions"""
    RED = "#FF6B6B"
    BLUE = "#4ECDC4"
    GREEN = "#45B7D1"
    PURPLE = "#9B59B6"
    ORANGE = "#F39C12"
    PINK = "#E84393"
    YELLOW = "#F1C40F"
    CYAN = "#3498DB"
    LIME = "#2ECC71"
    INDIGO = "#6C5CE7"
    TURQUOISE = "#1ABC9C"
    CORAL = "#FF7675"


class Polygon(ABC):
    """Abstract base class for polygons"""
    
    def __init__(self, turtle_obj, side_length, fill_color, outline_color, animation_speed=1):
        self.turtle = turtle_obj
        self.side_length = side_length
        self.fill_color = fill_color
        self.outline_color = outline_color
        self.animation_speed = animation_speed
        self.area = 0
        self.perimeter = 0
    
    @abstractmethod
    def draw(self):
        """Draw the polygon"""
        pass
    
    @abstractmethod
    def calculate_area(self):
        """Calculate area of polygon"""
        pass
    
    @abstractmethod
    def calculate_perimeter(self):
        """Calculate perimeter of polygon"""
        pass
    
    @abstractmethod
    def get_info(self):
        """Get polygon information"""
        pass
    
    def setup_turtle(self):
        """Setup turtle properties"""
        self.turtle.speed(self.animation_speed)
        self.turtle.fillcolor(self.fill_color)
        self.turtle.pencolor(self.outline_color)
        self.turtle.pensize(3)


class Triangle(Polygon):
    """Triangle polygon class"""
    
    def __init__(self, turtle_obj, side_length=100, fill_color=Color.RED.value, 
                 outline_color="black", animation_speed=3):
        super().__init__(turtle_obj, side_length, fill_color, outline_color, animation_speed)
        self.angles = [60, 60, 60]  # Equilateral triangle
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw equilateral triangle"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        
        # Draw triangle
        for i in range(3):
            self.turtle.forward(self.side_length)
            self.turtle.left(120)
            time.sleep(0.1)
        
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of equilateral triangle"""
        self.area = (math.sqrt(3) / 4) * (self.side_length ** 2)
        return self.area
    
    def calculate_perimeter(self):
        """Calculate perimeter of triangle"""
        self.perimeter = 3 * self.side_length
        return self.perimeter
    
    def get_info(self):
        """Get triangle information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                    TRIANGLE INFO                          ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Equilateral Triangle                              ║
║  Side Length: {self.side_length} pixels                  ║
║  Angles: {self.angles[0]}°, {self.angles[1]}°, {self.angles[2]}°              ║
║  Perimeter: {self.perimeter:.2f} pixels                  ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class Rectangle(Polygon):
    """Rectangle polygon class"""
    
    def __init__(self, turtle_obj, length=150, width=100, fill_color=Color.BLUE.value, 
                 outline_color="black", animation_speed=3):
        self.length = length
        self.width = width
        super().__init__(turtle_obj, length, fill_color, outline_color, animation_speed)
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw rectangle"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        
        # Draw rectangle
        for i in range(2):
            self.turtle.forward(self.length)
            self.turtle.left(90)
            time.sleep(0.1)
            self.turtle.forward(self.width)
            self.turtle.left(90)
            time.sleep(0.1)
        
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of rectangle"""
        self.area = self.length * self.width
        return self.area
    
    def calculate_perimeter(self):
        """Calculate perimeter of rectangle"""
        self.perimeter = 2 * (self.length + self.width)
        return self.perimeter
    
    def get_info(self):
        """Get rectangle information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                   RECTANGLE INFO                          ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Rectangle                                          ║
║  Length: {self.length} pixels                            ║
║  Width: {self.width} pixels                              ║
║  Perimeter: {self.perimeter:.2f} pixels                  ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class Hexagon(Polygon):
    """Hexagon polygon class"""
    
    def __init__(self, turtle_obj, side_length=80, fill_color=Color.PURPLE.value, 
                 outline_color="black", animation_speed=3):
        super().__init__(turtle_obj, side_length, fill_color, outline_color, animation_speed)
        self.angles = [60, 60, 60, 60, 60, 60]  # Regular hexagon
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw regular hexagon"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        
        # Draw hexagon
        for i in range(6):
            self.turtle.forward(self.side_length)
            self.turtle.left(60)
            time.sleep(0.1)
        
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of regular hexagon"""
        self.area = (3 * math.sqrt(3) / 2) * (self.side_length ** 2)
        return self.area
    
    def calculate_perimeter(self):
        """Calculate perimeter of hexagon"""
        self.perimeter = 6 * self.side_length
        return self.perimeter
    
    def get_info(self):
        """Get hexagon information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                    HEXAGON INFO                           ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Regular Hexagon                                    ║
║  Side Length: {self.side_length} pixels                  ║
║  Angles: 60° (each)                                       ║
║  Perimeter: {self.perimeter:.2f} pixels                  ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class Circle(Polygon):
    """Circle polygon class"""
    
    def __init__(self, turtle_obj, radius=80, fill_color=Color.GREEN.value, 
                 outline_color="black", animation_speed=3):
        self.radius = radius
        super().__init__(turtle_obj, radius, fill_color, outline_color, animation_speed)
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw circle"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        self.turtle.circle(self.radius)
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of circle"""
        self.area = math.pi * (self.radius ** 2)
        return self.area
    
    def calculate_perimeter(self):
        """Calculate circumference of circle"""
        self.perimeter = 2 * math.pi * self.radius
        return self.perimeter
    
    def get_info(self):
        """Get circle information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                    CIRCLE INFO                            ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Circle                                             ║
║  Radius: {self.radius} pixels                            ║
║  Diameter: {2 * self.radius} pixels                      ║
║  Circumference: {self.perimeter:.2f} pixels              ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class Pentagon(Polygon):
    """Pentagon polygon class"""
    
    def __init__(self, turtle_obj, side_length=80, fill_color=Color.ORANGE.value, 
                 outline_color="black", animation_speed=3):
        super().__init__(turtle_obj, side_length, fill_color, outline_color, animation_speed)
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw regular pentagon"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        
        # Draw pentagon
        for i in range(5):
            self.turtle.forward(self.side_length)
            self.turtle.left(72)
            time.sleep(0.1)
        
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of regular pentagon"""
        self.area = (self.side_length ** 2 * math.sqrt(25 + 10 * math.sqrt(5))) / 4
        return self.area
    
    def calculate_perimeter(self):
        """Calculate perimeter of pentagon"""
        self.perimeter = 5 * self.side_length
        return self.perimeter
    
    def get_info(self):
        """Get pentagon information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                   PENTAGON INFO                           ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Regular Pentagon                                   ║
║  Side Length: {self.side_length} pixels                  ║
║  Angles: 108° (each)                                      ║
║  Perimeter: {self.perimeter:.2f} pixels                  ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class Octagon(Polygon):
    """Octagon polygon class"""
    
    def __init__(self, turtle_obj, side_length=60, fill_color=Color.PINK.value, 
                 outline_color="black", animation_speed=3):
        super().__init__(turtle_obj, side_length, fill_color, outline_color, animation_speed)
        self.calculate_area()
        self.calculate_perimeter()
    
    def draw(self):
        """Draw regular octagon"""
        self.setup_turtle()
        
        self.turtle.begin_fill()
        
        # Draw octagon
        for i in range(8):
            self.turtle.forward(self.side_length)
            self.turtle.left(45)
            time.sleep(0.1)
        
        self.turtle.end_fill()
    
    def calculate_area(self):
        """Calculate area of regular octagon"""
        self.area = 2 * (1 + math.sqrt(2)) * (self.side_length ** 2)
        return self.area
    
    def calculate_perimeter(self):
        """Calculate perimeter of octagon"""
        self.perimeter = 8 * self.side_length
        return self.perimeter
    
    def get_info(self):
        """Get octagon information"""
        info = f"""
╔═══════════════════════════════════════════════════════════╗
║                    OCTAGON INFO                           ║
╠═══════════════════════════════════════════════════════════╣
║  Type: Regular Octagon                                    ║
║  Side Length: {self.side_length} pixels                  ║
║  Angles: 135° (each)                                      ║
║  Perimeter: {self.perimeter:.2f} pixels                  ║
║  Area: {self.area:.2f} square pixels                     ║
║  Fill Color: {self.fill_color}                           ║
║  Outline Color: {self.outline_color}                     ║
╚═══════════════════════════════════════════════════════════╝
        """
        return info


class PolygonDrawer:
    """Main class to manage polygon drawing"""
    
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(width=1200, height=800)
        self.screen.title("Polygon Drawing Program - Turtle Graphics")
        self.screen.bgcolor("#F0F0F0")
        
        self.turtle = turtle.Turtle()
        self.turtle.speed(0)
        
        self.polygons = []
    
    def draw_title(self):
        """Draw title on screen"""
        title_turtle = turtle.Turtle()
        title_turtle.hideturtle()
        title_turtle.speed(0)
        title_turtle.penup()
        title_turtle.goto(0, 360)
        title_turtle.pencolor("#333333")
        title_turtle.write("POLYGON DRAWING WITH TURTLE GRAPHICS", 
                          align="center", 
                          font=("Arial", 24, "bold"))
        title_turtle.penup()
    
    def draw_polygon(self, polygon, x, y):
        """Draw a single polygon at specified position"""
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.turtle.pendown()
        polygon.draw()
        
        # Draw label
        label_turtle = turtle.Turtle()
        label_turtle.hideturtle()
        label_turtle.speed(0)
        label_turtle.penup()
        label_turtle.goto(x, y - 120)
        label_turtle.pencolor("#333333")
        
        polygon_type = type(polygon).__name__
        label_turtle.write(f"{polygon_type}\nArea: {polygon.area:.0f}\nPerimeter: {polygon.perimeter:.0f}", 
                          align="center", 
                          font=("Arial", 10, "bold"))
        
        self.polygons.append(polygon)
    
    def draw_all_shapes_demo(self):
        """Draw all shapes in a demo layout"""
        self.draw_title()
        
        # Triangle
        triangle = Triangle(self.turtle, side_length=100, 
                           fill_color=Color.RED.value, 
                           outline_color="#CC0000")
        self.draw_polygon(triangle, -400, 100)
        
        # Rectangle
        rectangle = Rectangle(self.turtle, length=150, width=100, 
                             fill_color=Color.BLUE.value, 
                             outline_color="#0066CC")
        self.draw_polygon(rectangle, 0, 100)
        
        # Hexagon
        hexagon = Hexagon(self.turtle, side_length=80, 
                         fill_color=Color.PURPLE.value, 
                         outline_color="#6600CC")
        self.draw_polygon(hexagon, 400, 100)
        
        # Pentagon
        pentagon = Pentagon(self.turtle, side_length=80, 
                           fill_color=Color.ORANGE.value, 
                           outline_color="#FF9900")
        self.draw_polygon(pentagon, -400, -200)
        
        # Circle
        circle = Circle(self.turtle, radius=60, 
                       fill_color=Color.GREEN.value, 
                       outline_color="#009900")
        self.draw_polygon(circle, 0, -200)
        
        # Octagon
        octagon = Octagon(self.turtle, side_length=60, 
                         fill_color=Color.PINK.value, 
                         outline_color="#FF0066")
        self.draw_polygon(octagon, 400, -200)
    
    def display_info(self):
        """Display all polygon information"""
        print("\n" + "="*60)
        print("POLYGON INFORMATION")
        print("="*60)
        
        for polygon in self.polygons:
            print(polygon.get_info())
    
    def create_custom_polygon(self):
        """Create custom polygon based on user input"""
        print("\n" + "="*60)
        print("CREATE CUSTOM POLYGON")
        print("="*60)
        
        print("\nAvailable Polygon Types:")
        print("1. Triangle")
        print("2. Rectangle")
        print("3. Pentagon")
        print("4. Hexagon")
        print("5. Octagon")
        print("6. Circle")
        
        polygon_type = input("\nSelect polygon (1-6): ").strip()
        
        try:
            side_length = int(input("Enter size (pixels): "))
            
            print("\nAvailable Colors:")
            colors_list = [
                "1. Red", "2. Blue", "3. Green", "4. Purple",
                "5. Orange", "6. Pink", "7. Yellow", "8. Cyan",
                "9. Lime", "10. Indigo", "11. Turquoise", "12. Coral"
            ]
            
            for color in colors_list:
                print(color)
            
            color_choice = int(input("\nSelect color (1-12): "))
            
            color_map = {
                1: Color.RED.value,
                2: Color.BLUE.value,
                3: Color.GREEN.value,
                4: Color.PURPLE.value,
                5: Color.ORANGE.value,
                6: Color.PINK.value,
                7: Color.YELLOW.value,
                8: Color.CYAN.value,
                9: Color.LIME.value,
                10: Color.INDIGO.value,
                11: Color.TURQUOISE.value,
                12: Color.CORAL.value
            }
            
            fill_color = color_map.get(color_choice, Color.BLUE.value)
            
            # Create custom turtle for this polygon
            custom_turtle = turtle.Turtle()
            
            if polygon_type == "1":
                polygon = Triangle(custom_turtle, side_length=side_length, 
                                  fill_color=fill_color)
            elif polygon_type == "2":
                width = int(input("Enter width (pixels): "))
                polygon = Rectangle(custom_turtle, length=side_length, width=width, 
                                   fill_color=fill_color)
            elif polygon_type == "3":
                polygon = Pentagon(custom_turtle, side_length=side_length, 
                                  fill_color=fill_color)
            elif polygon_type == "4":
                polygon = Hexagon(custom_turtle, side_length=side_length, 
                                 fill_color=fill_color)
            elif polygon_type == "5":
                polygon = Octagon(custom_turtle, side_length=side_length, 
                                 fill_color=fill_color)
            elif polygon_type == "6":
                polygon = Circle(custom_turtle, radius=side_length, 
                                fill_color=fill_color)
            else:
                print("Invalid choice!")
                return
            
            # Draw at center
            custom_turtle.penup()
            custom_turtle.goto(0, 0)
            custom_turtle.pendown()
            polygon.draw()
            
            print(polygon.get_info())
        
        except ValueError:
            print("Invalid input!")
    
    def animate_polygon(self, polygon_type="triangle"):
        """Animate a polygon with rotating effect"""
        print(f"\nAnimating {polygon_type}...")
        
        custom_turtle = turtle.Turtle()
        
        if polygon_type.lower() == "triangle":
            polygon = Triangle(custom_turtle, side_length=80, 
                              fill_color=Color.RED.value)
        elif polygon_type.lower() == "hexagon":
            polygon = Hexagon(custom_turtle, side_length=80, 
                             fill_color=Color.PURPLE.value)
        else:
            polygon = Rectangle(custom_turtle, length=100, width=80, 
                               fill_color=Color.BLUE.value)
        
        for angle in range(0, 360, 45):
            custom_turtle.clear()
            custom_turtle.penup()
            custom_turtle.goto(0, 0)
            custom_turtle.setheading(angle)
            custom_turtle.pendown()
            polygon.draw()
            time.sleep(0.2)
    
    def show_menu(self):
        """Display menu"""
        print("\n" + "="*60)
        print("POLYGON DRAWING PROGRAM - MENU")
        print("="*60)
        print("\n1. Draw All Shapes Demo")
        print("2. Create Custom Polygon")
        print("3. Animate Polygon")
        print("4. View Polygon Information")
        print("5. Clear Screen")
        print("6. Exit")
    
    def run(self):
        """Run the program"""
        print("\n" + "="*60)
        print("WELCOME TO POLYGON DRAWING WITH TURTLE GRAPHICS!")
        print("="*60)
        
        while True:
            self.show_menu()
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                print("\nDrawing all shapes...")
                self.draw_all_shapes_demo()
                print("\nAll shapes drawn! Click the window to continue.")
                self.screen.exitonclick()
            
            elif choice == "2":
                self.create_custom_polygon()
                print("\nClick the window to continue.")
                try:
                    self.screen.exitonclick()
                except:
                    pass
            
            elif choice == "3":
                print("\nAvailable animations:")
                print("1. Triangle")
                print("2. Hexagon")
                print("3. Rectangle")
                
                anim_choice = input("Select (1-3): ").strip()
                
                anim_map = {
                    "1": "triangle",
                    "2": "hexagon",
                    "3": "rectangle"
                }
                
                self.animate_polygon(anim_map.get(anim_choice, "triangle"))
            
            elif choice == "4":
                if self.polygons:
                    self.display_info()
                else:
                    print("\nNo polygons drawn yet! Draw some first.")
            
            elif choice == "5":
                self.screen.clear()
                self.turtle.clear()
                print("\nScreen cleared!")
            
            elif choice == "6":
                print("\nThank you for using Polygon Drawing Program!")
                self.screen.bye()
                break
            
            else:
                print("\nInvalid choice! Please try again.")


# ============= MAIN PROGRAM =============

if __name__ == "__main__":
    drawer = PolygonDrawer()
    drawer.run()