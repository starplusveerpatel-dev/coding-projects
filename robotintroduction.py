# Robot Introduction Program using OOP Concepts

from abc import ABC, abstractmethod
from datetime import datetime
import time

class Color:
    """ANSI color codes"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class RobotPart(ABC):
    """Abstract base class for robot parts"""
    
    def __init__(self, name, material, weight):
        self.name = name
        self.material = material
        self.weight = weight
        self.status = "Operational"
    
    @abstractmethod
    def describe(self):
        """Describe the robot part"""
        pass
    
    @abstractmethod
    def function(self):
        """Describe the function of the part"""
        pass
    
    def __str__(self):
        return f"{self.name} ({self.material}, {self.weight}kg)"


class Head(RobotPart):
    """Robot head"""
    
    def __init__(self, camera_resolution="4K", microphones=2):
        super().__init__("Head", "Titanium Alloy", 2.5)
        self.camera_resolution = camera_resolution
        self.microphones = microphones
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT HEAD                    ║
        ╠═══════════════════════════════════════╣
        ║ Material: {self.material:<25} ║
        ║ Weight: {self.weight}kg{' ':<28} ║
        ║ Camera Resolution: {self.camera_resolution:<18} ║
        ║ Microphones: {self.microphones}{' ':<32} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Head: Vision and audio processing, facial recognition, emotion detection"


class Eyes(RobotPart):
    """Robot eyes"""
    
    def __init__(self, color="LED Blue", vision_range=50):
        super().__init__("Eyes", "Optical Glass", 0.5)
        self.color = color
        self.vision_range = vision_range
        self.is_blinking = False
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT EYES                    ║
        ╠═══════════════════════════════════════╣
        ║ Color: {self.color:<30} ║
        ║ Vision Range: {self.vision_range}m{' ':<26} ║
        ║ Status: {self.status:<30} ║
        ║ Blinking: {str(self.is_blinking):<27} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Eyes: Detect objects, recognize faces, measure distance and depth"
    
    def blink(self):
        """Robot blinks"""
        self.is_blinking = True
        return "👁 Blink! 👁"


class Mouth(RobotPart):
    """Robot mouth"""
    
    def __init__(self, languages=5):
        super().__init__("Mouth", "Flexible Polymer", 0.3)
        self.languages = languages
        self.current_emotion = "Neutral"
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT MOUTH                   ║
        ╠═══════════════════════════════════════╣
        ║ Material: {self.material:<25} ║
        ║ Languages: {self.languages}{' ':<31} ║
        ║ Current Emotion: {self.current_emotion:<20} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Mouth: Speech synthesis, emotion expression, lip synchronization"
    
    def smile(self):
        """Robot smiles"""
        self.current_emotion = "Happy"
        return "😊 Smiling!"
    
    def speak(self, message):
        """Robot speaks"""
        return f'🗣️ Saying: "{message}"'


class Arms(RobotPart):
    """Robot arms"""
    
    def __init__(self, grip_strength=50, degrees_of_freedom=7):
        super().__init__("Arms", "Carbon Fiber", 8.0)
        self.grip_strength = grip_strength
        self.degrees_of_freedom = degrees_of_freedom
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT ARMS                    ║
        ╠═══════════════════════════════════════╣
        ║ Material: {self.material:<25} ║
        ║ Weight: {self.weight}kg{' ':<28} ║
        ║ Grip Strength: {self.grip_strength}N{' ':<28} ║
        ║ Degrees of Freedom: {self.degrees_of_freedom}{' ':<22} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Arms: Object manipulation, gesturing, reaching, lifting, precise movements"
    
    def wave(self):
        """Robot waves"""
        return "👋 Waving!"
    
    def grab_object(self, obj_name):
        """Robot grabs an object"""
        return f"🤖 Grabbed {obj_name}!"


class Torso(RobotPart):
    """Robot torso"""
    
    def __init__(self, power_capacity=10000):
        super().__init__("Torso", "Aluminum Frame", 15.0)
        self.power_capacity = power_capacity
        self.current_power = power_capacity
    
    def describe(self):
        battery_percentage = (self.current_power / self.power_capacity) * 100
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT TORSO                   ║
        ╠═══════════════════════════════════════╣
        ║ Material: {self.material:<25} ║
        ║ Weight: {self.weight}kg{' ':<28} ║
        ║ Power Capacity: {self.power_capacity}mAh{' ':<20} ║
        ║ Current Battery: {battery_percentage:.1f}%{' ':<26} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Torso: Main processor, power management, structural support, servo motors"
    
    def charge(self):
        """Charge the robot"""
        self.current_power = self.power_capacity
        return "⚡ Charging complete!"


class Legs(RobotPart):
    """Robot legs"""
    
    def __init__(self, max_speed=5, stance_types=4):
        super().__init__("Legs", "Titanium Steel", 12.0)
        self.max_speed = max_speed
        self.stance_types = stance_types
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         ROBOT LEGS                    ║
        ╠═══════════════════════════════════════╣
        ║ Material: {self.material:<25} ║
        ║ Weight: {self.weight}kg{' ':<28} ║
        ║ Max Speed: {self.max_speed}m/s{' ':<26} ║
        ║ Stance Types: {self.stance_types}{' ':<30} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return "Legs: Locomotion, balance, stability, climbing, adaptive gait control"
    
    def walk(self, distance):
        """Robot walks"""
        return f"🚶 Walking {distance}m!"
    
    def dance(self):
        """Robot dances"""
        return "💃 Dancing!"


class Sensor(RobotPart):
    """Robot sensor"""
    
    def __init__(self, sensor_type, accuracy):
        super().__init__(f"{sensor_type} Sensor", "Silicon", 0.2)
        self.sensor_type = sensor_type
        self.accuracy = accuracy
    
    def describe(self):
        return f"""
        ╔═══════════════════════════════════════╗
        ║         {self.sensor_type.upper()} SENSOR{' '*(20-len(self.sensor_type))} ║
        ╠═══════════════════════════════════════╣
        ║ Type: {self.sensor_type:<29} ║
        ║ Accuracy: {self.accuracy}%{' ':<26} ║
        ║ Status: {self.status:<30} ║
        ╚═══════════════════════════════════════╝
        """
    
    def function(self):
        return f"{self.sensor_type} Sensor: Detect and measure environmental parameters"


class Robot:
    """Main Robot class"""
    
    def __init__(self, name, model, year, color):
        self.name = name
        self.model = model
        self.year = year
        self.color = color
        self.creation_time = datetime.now()
        self.status = "Standby"
        self.mood = "Neutral"
        
        # Robot parts
        self.head = Head(camera_resolution="8K", microphones=4)
        self.eyes = Eyes(color="LED Blue", vision_range=100)
        self.mouth = Mouth(languages=10)
        self.arms = Arms(grip_strength=75, degrees_of_freedom=7)
        self.torso = Torso(power_capacity=10000)
        self.legs = Legs(max_speed=3, stance_types=5)
        
        # Sensors
        self.sensors = {
            'temperature': Sensor("Temperature", 99.5),
            'distance': Sensor("Distance", 98.0),
            'motion': Sensor("Motion", 99.9),
            'pressure': Sensor("Pressure", 97.5)
        }
        
        # Personality traits
        self.personality_traits = ["Helpful", "Intelligent", "Friendly", "Creative", "Adaptive"]
        self.special_abilities = [
            "Machine Learning",
            "Natural Language Processing",
            "Real-time Object Recognition",
            "Autonomous Navigation",
            "Emotion Recognition"
        ]
    
    def introduce_basic(self):
        """Robot introduces itself - basic info"""
        intro = f"""
{Color.BOLD}{Color.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                    ROBOT INTRODUCTION                        ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  Hello! My name is {self.name:<40} ║
║  Model: {self.model:<53} ║
║  Manufacturing Year: {self.year:<42} ║
║  Color: {self.color:<51} ║
║  Created: {str(self.creation_time.date()):<50} ║
║  Status: {self.status:<52} ║
║  Mood: {self.mood:<53} ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║ "I am ready to assist and learn with you!"                 ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return intro
    
    def introduce_personality(self):
        """Robot introduces its personality"""
        personality = f"""
{Color.BOLD}{Color.GREEN}
╔══════════════════════════════════════════════════════════════╗
║                    MY PERSONALITY                            ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  Traits:                                                     ║
"""
        for trait in self.personality_traits:
            personality += f"║    ✓ {trait:<55} ║\n"
        
        personality += f"""║                                                              ║
║  I am designed to be a reliable companion who can adapt    ║
║  to various situations and provide intelligent assistance.  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return personality
    
    def show_body_parts(self):
        """Display all robot body parts"""
        display = f"""
{Color.BOLD}{Color.YELLOW}
╔══════════════════════════════════════════════════════════════╗
║                      MY BODY PARTS                           ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        
        parts = [
            self.head,
            self.eyes,
            self.mouth,
            self.arms,
            self.torso,
            self.legs
        ]
        
        for part in parts:
            display += part.describe() + "\n"
        
        return display
    
    def show_sensors(self):
        """Display all sensors"""
        display = f"""
{Color.BOLD}{Color.BLUE}
╔══════════════════════════════════════════════════════════════╗
║                    MY SENSORS                                ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        
        for sensor_name, sensor in self.sensors.items():
            display += sensor.describe() + "\n"
        
        return display
    
    def show_abilities(self):
        """Display special abilities"""
        abilities = f"""
{Color.BOLD}{Color.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                   SPECIAL ABILITIES                          ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
"""
        for i, ability in enumerate(self.special_abilities, 1):
            abilities += f"║  {i}. {ability:<54} ║\n"
        
        abilities += f"""║                                                              ║
║  With these abilities, I can perform complex tasks,        ║
║  understand natural language, and adapt to new             ║
║  environments efficiently.                                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return abilities
    
    def perform_action(self, action):
        """Perform an action"""
        actions = {
            'wave': self.arms.wave(),
            'smile': self.mouth.smile(),
            'blink': self.eyes.blink(),
            'speak': self.mouth.speak("Hello, it's nice to meet you!"),
            'walk': self.legs.walk(5),
            'dance': self.legs.dance(),
            'grab': self.arms.grab_object("object"),
            'charge': self.torso.charge()
        }
        
        return actions.get(action, "Action not recognized!")
    
    def system_check(self):
        """Perform system check"""
        check = f"""
{Color.BOLD}{Color.GREEN}
╔══════════════════════════════════════════════════════════════╗
║                  SYSTEM HEALTH CHECK                         ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
"""
        
        parts = {
            'Head': self.head.status,
            'Eyes': self.eyes.status,
            'Mouth': self.mouth.status,
            'Arms': self.arms.status,
            'Torso': self.torso.status,
            'Legs': self.legs.status
        }
        
        for part_name, part_status in parts.items():
            status_symbol = "✓" if part_status == "Operational" else "✗"
            check += f"║  {status_symbol} {part_name:<50} {part_status:<8} ║\n"
        
        battery = (self.torso.current_power / self.torso.power_capacity) * 100
        check += f"""║                                                              ║
║  Battery Level: {battery:.1f}%{' ':<48} ║
║  All systems operational! Ready for duty.                   ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return check
    
    def full_introduction(self):
        """Complete robot introduction"""
        full_intro = ""
        
        full_intro += self.introduce_basic()
        time.sleep(1)
        
        # Perform actions
        print(f"{Color.CYAN}🤖 Performing introduction actions...{Color.END}\n")
        
        actions = [
            ('wave', "Wave", self.arms.wave()),
            ('smile', "Smile", self.mouth.smile()),
            ('blink', "Blink", self.eyes.blink()),
            ('speak', "Speak", self.mouth.speak("I'm delighted to meet you!"))
        ]
        
        for action_type, action_name, result in actions:
            print(f"{action_name}: {result}")
            time.sleep(0.5)
        
        full_intro += "\n\n" + self.introduce_personality()
        time.sleep(1)
        
        full_intro += "\n\n" + self.show_body_parts()
        time.sleep(1)
        
        full_intro += "\n\n" + self.show_sensors()
        time.sleep(1)
        
        full_intro += "\n\n" + self.show_abilities()
        time.sleep(1)
        
        full_intro += "\n\n" + self.system_check()
        
        return full_intro
    
    def __str__(self):
        return f"{self.name} ({self.model}) - {self.status}"


class RobotFactory:
    """Factory for creating robots"""
    
    @staticmethod
    def create_robot(robot_type="Standard"):
        """Create different types of robots"""
        
        if robot_type == "Standard":
            return Robot("ARIA", "RT-2024-Pro", 2024, "Metallic Silver")
        
        elif robot_type == "Industrial":
            robot = Robot("TITAN", "RT-2024-Industrial", 2024, "Deep Black")
            robot.arms.grip_strength = 150
            robot.arms.weight = 20
            return robot
        
        elif robot_type == "Medical":
            robot = Robot("MEDIC-X", "RT-2024-Medical", 2024, "Sterile White")
            robot.head.camera_resolution = "16K"
            robot.sensors['pressure'].accuracy = 99.99
            return robot
        
        else:
            return Robot("GENERIC", "RT-2024-Basic", 2024, "Default Gray")


# ============= MAIN MENU INTERFACE =============

def display_menu():
    """Display main menu"""
    print(f"""
{Color.BOLD}{Color.CYAN}
╔══════════════════════════════════════════════════════════════╗
║              ROBOT INTRODUCTION SYSTEM                       ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  1. Full Robot Introduction                                 ║
║  2. Basic Introduction                                      ║
║  3. Show Body Parts                                         ║
║  4. Show Sensors                                            ║
║  5. Show Special Abilities                                  ║
║  6. Perform Action                                          ║
║  7. System Health Check                                     ║
║  8. Create Different Robot Type                             ║
║  9. Robot Comparison                                        ║
║  10. Exit                                                    ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
    """)


def show_action_menu():
    """Show available actions"""
    print(f"""
{Color.YELLOW}
Available Actions:
  1. Wave
  2. Smile
  3. Blink
  4. Speak
  5. Walk
  6. Dance
  7. Grab Object
  8. Charge
{Color.END}
    """)


# ============= MAIN PROGRAM =============

def main():
    """Main program"""
    
    # Create default robot
    robot = RobotFactory.create_robot("Standard")
    robots = [robot]
    
    print(f"{Color.BOLD}{Color.HEADER}")
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║          WELCOME TO ROBOT INTRODUCTION SYSTEM                ║")
    print("║                Using OOP Concepts                            ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print(f"{Color.END}\n")
    
    while True:
        display_menu()
        
        try:
            choice = input(f"{Color.GREEN}Enter your choice (1-10): {Color.END}").strip()
            
            if choice == '1':
                # Full introduction
                print(f"\n{Color.BOLD}{Color.CYAN}Initializing full introduction...{Color.END}\n")
                print(robot.full_introduction())
            
            elif choice == '2':
                # Basic introduction
                print(robot.introduce_basic())
            
            elif choice == '3':
                # Show body parts
                print(robot.show_body_parts())
            
            elif choice == '4':
                # Show sensors
                print(robot.show_sensors())
            
            elif choice == '5':
                # Show abilities
                print(robot.show_abilities())
            
            elif choice == '6':
                # Perform action
                show_action_menu()
                action_choice = input(f"{Color.GREEN}Choose action (1-8): {Color.END}").strip()
                
                action_map = {
                    '1': 'wave',
                    '2': 'smile',
                    '3': 'blink',
                    '4': 'speak',
                    '5': 'walk',
                    '6': 'dance',
                    '7': 'grab',
                    '8': 'charge'
                }
                
                if action_choice in action_map:
                    result = robot.perform_action(action_map[action_choice])
                    print(f"\n{Color.GREEN}{result}{Color.END}\n")
                else:
                    print(f"\n{Color.RED}Invalid action!{Color.END}\n")
            
            elif choice == '7':
                # System health check
                print(robot.system_check())
            
            elif choice == '8':
                # Create different robot
                print(f"""
{Color.CYAN}
Available Robot Types:
  1. Standard Robot
  2. Industrial Robot
  3. Medical Robot
{Color.END}
                """)
                
                robot_choice = input(f"{Color.GREEN}Choose robot type (1-3): {Color.END}").strip()
                
                robot_map = {
                    '1': 'Standard',
                    '2': 'Industrial',
                    '3': 'Medical'
                }
                
                if robot_choice in robot_map:
                    robot = RobotFactory.create_robot(robot_map[robot_choice])
                    robots.append(robot)
                    print(f"\n{Color.GREEN}✓ New robot created: {robot.name}{Color.END}\n")
                    print(robot.introduce_basic())
                else:
                    print(f"\n{Color.RED}Invalid choice!{Color.END}\n")
            
            elif choice == '9':
                # Robot comparison
                if len(robots) < 2:
                    print(f"\n{Color.RED}Create at least 2 robots for comparison!{Color.END}\n")
                else:
                    print(f"""
{Color.BOLD}{Color.CYAN}
╔══════════════════════════════════════════════════════════════╗
║              ROBOT COMPARISON                                ║
╠══════════════════════════════════════════════════════════════╣
║
""")
                    
                    for i, r in enumerate(robots, 1):
                        print(f"║  Robot {i}: {r.name}")
                        print(f"║    Model: {r.model}")
                        print(f"║    Arm Grip: {r.arms.grip_strength}N")
                        print(f"║    Max Speed: {r.legs.max_speed}m/s")
                        print(f"║    Battery: {(r.torso.current_power/r.torso.power_capacity)*100:.1f}%")
                        print(f"║")
                    
                    print(f"""║
╚══════════════════════════════════════════════════════════════╝
{Color.END}
                    """)
            
            elif choice == '10':
                # Exit
                print(f"\n{Color.BOLD}{Color.GREEN}")
                print("╔══════════════════════════════════════════════════════════════╗")
                print("║  Thank you for using Robot Introduction System!             ║")
                print("║  Goodbye! 🤖                                                ║")
                print("╚══════════════════════════════════════════════════════════════╝")
                print(f"{Color.END}\n")
                break
            
            else:
                print(f"\n{Color.RED}✗ Invalid choice!{Color.END}\n")
        
        except KeyboardInterrupt:
            print(f"\n\n{Color.YELLOW}Program interrupted by user.{Color.END}\n")
            break
        except Exception as e:
            print(f"\n{Color.RED}✗ Error: {str(e)}{Color.END}\n")


# Run the program
if __name__ == "__main__":
    main()