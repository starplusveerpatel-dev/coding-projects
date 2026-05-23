# Tuple to List Conversion Program using OOP Concepts

from abc import ABC, abstractmethod
from typing import Any, List, Tuple
import json
from datetime import datetime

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


class Converter(ABC):
    """Abstract base class for converters"""
    
    def __init__(self, input_data):
        self.input_data = input_data
        self.output_data = None
        self.conversion_time = None
        self.is_successful = False
        self.error_message = None
    
    @abstractmethod
    def convert(self):
        """Convert data"""
        pass
    
    @abstractmethod
    def validate(self):
        """Validate input data"""
        pass
    
    def __str__(self):
        return f"Converter(Input: {type(self.input_data).__name__}, Output: {type(self.output_data).__name__ if self.output_data else 'None'})"


class TupleToListConverter(Converter):
    """Converts tuple to list"""
    
    def __init__(self, input_tuple):
        super().__init__(input_tuple)
    
    def validate(self):
        """Validate if input is tuple"""
        if isinstance(self.input_data, tuple):
            return True, "Valid tuple input"
        else:
            return False, f"Input is not a tuple. Type: {type(self.input_data).__name__}"
    
    def convert(self):
        """Convert tuple to list"""
        try:
            start_time = datetime.now()
            
            is_valid, message = self.validate()
            
            if not is_valid:
                self.is_successful = False
                self.error_message = message
                return False, message
            
            # Convert tuple to list
            self.output_data = list(self.input_data)
            
            end_time = datetime.now()
            self.conversion_time = (end_time - start_time).total_seconds()
            
            self.is_successful = True
            return True, f"Successfully converted tuple to list"
        
        except Exception as e:
            self.is_successful = False
            self.error_message = str(e)
            return False, f"Conversion error: {str(e)}"
    
    def convert_nested(self):
        """Convert nested tuples to nested lists"""
        try:
            def convert_recursive(data):
                if isinstance(data, tuple):
                    return [convert_recursive(item) for item in data]
                elif isinstance(data, list):
                    return [convert_recursive(item) for item in data]
                else:
                    return data
            
            self.output_data = convert_recursive(self.input_data)
            self.is_successful = True
            return True, "Successfully converted nested tuples to nested lists"
        
        except Exception as e:
            self.is_successful = False
            self.error_message = str(e)
            return False, f"Nested conversion error: {str(e)}"
    
    def display_result(self):
        """Display conversion result"""
        result = f"""
{Color.BOLD}{Color.CYAN}
╔═══════════════════════════════════════════════════════════════════╗
║              TUPLE TO LIST CONVERSION RESULT                      ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  Input Data:                                                      ║
║    Type: Tuple                                                    ║
║    Value: {str(self.input_data):<48} ║
║    Length: {len(self.input_data) if isinstance(self.input_data, tuple) else 0:<48} ║
║                                                                   ║
║  Output Data:                                                     ║
║    Type: List                                                     ║
║    Value: {str(self.output_data):<48} ║
║    Length: {len(self.output_data) if self.output_data else 0:<48} ║
║                                                                   ║
║  Status: {('✓ Success' if self.is_successful else '✗ Failed'):<55} ║
║  Conversion Time: {(f'{self.conversion_time*1000:.2f}ms' if self.conversion_time else 'N/A'):<43} ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class AdvancedTupleConverter(Converter):
    """Advanced tuple converter with additional features"""
    
    def __init__(self, input_tuple):
        super().__init__(input_tuple)
        self.element_types = {}
        self.statistics = {}
    
    def validate(self):
        """Validate input"""
        if isinstance(self.input_data, tuple):
            return True, "Valid tuple"
        return False, f"Not a tuple: {type(self.input_data).__name__}"
    
    def convert(self):
        """Convert with analysis"""
        is_valid, message = self.validate()
        
        if not is_valid:
            self.is_successful = False
            self.error_message = message
            return False, message
        
        try:
            self.output_data = list(self.input_data)
            self.analyze_elements()
            self.is_successful = True
            return True, "Conversion successful with analysis"
        
        except Exception as e:
            self.is_successful = False
            self.error_message = str(e)
            return False, f"Error: {str(e)}"
    
    def analyze_elements(self):
        """Analyze tuple elements"""
        # Count element types
        self.element_types = {}
        for element in self.input_data:
            elem_type = type(element).__name__
            self.element_types[elem_type] = self.element_types.get(elem_type, 0) + 1
        
        # Calculate statistics
        numeric_elements = [x for x in self.input_data if isinstance(x, (int, float))]
        
        if numeric_elements:
            self.statistics = {
                'sum': sum(numeric_elements),
                'average': sum(numeric_elements) / len(numeric_elements),
                'min': min(numeric_elements),
                'max': max(numeric_elements),
                'count': len(numeric_elements)
            }
    
    def get_element_types(self):
        """Get element types distribution"""
        return self.element_types
    
    def get_statistics(self):
        """Get statistics"""
        return self.statistics
    
    def display_detailed_result(self):
        """Display detailed analysis"""
        result = f"""
{Color.BOLD}{Color.GREEN}
╔═══════════════════════════════════════════════════════════════════╗
║           ADVANCED TUPLE TO LIST CONVERSION                       ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  INPUT TUPLE:                                                     ║
║    {str(self.input_data):<64} ║
║                                                                   ║
║  OUTPUT LIST:                                                     ║
║    {str(self.output_data):<64} ║
║                                                                   ║
║  ELEMENT TYPES DISTRIBUTION:                                      ║
"""
        
        for elem_type, count in self.element_types.items():
            result += f"║    {elem_type:<20} : {count} element(s){' '*(37-len(str(count)))} ║\n"
        
        result += f"""║                                                                   ║
"""
        
        if self.statistics:
            result += f"""║  NUMERIC STATISTICS:                                              ║
║    Sum: {self.statistics.get('sum', 'N/A'):<57} ║
║    Average: {self.statistics.get('average', 'N/A'):<54} ║
║    Min: {self.statistics.get('min', 'N/A'):<57} ║
║    Max: {self.statistics.get('max', 'N/A'):<57} ║
║    Count: {self.statistics.get('count', 'N/A'):<56} ║
║                                                                   ║
"""
        
        result += f"""║  CONVERSION STATUS: {('✓ Success' if self.is_successful else '✗ Failed'):<48} ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class BatchConverter:
    """Batch convert multiple tuples"""
    
    def __init__(self):
        self.conversions = []
        self.statistics = {
            'total': 0,
            'successful': 0,
            'failed': 0
        }
    
    def add_conversion(self, tuple_data):
        """Add tuple for conversion"""
        converter = TupleToListConverter(tuple_data)
        success, message = converter.convert()
        
        self.conversions.append({
            'input': tuple_data,
            'output': converter.output_data,
            'success': success,
            'message': message,
            'time': converter.conversion_time
        })
        
        self.statistics['total'] += 1
        if success:
            self.statistics['successful'] += 1
        else:
            self.statistics['failed'] += 1
    
    def display_batch_results(self):
        """Display batch conversion results"""
        result = f"""
{Color.BOLD}{Color.CYAN}
╔═══════════════════════════════════════════════════════════════════╗
║           BATCH CONVERSION RESULTS                                 ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  Total Conversions: {self.statistics['total']:<48} ║
║  Successful: {self.statistics['successful']:<53} ║
║  Failed: {self.statistics['failed']:<56} ║
║  Success Rate: {(self.statistics['successful']/self.statistics['total']*100 if self.statistics['total'] > 0 else 0):.1f}%{' '*(47)} ║
║                                                                   ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
"""
        
        for i, conversion in enumerate(self.conversions, 1):
            status = "✓" if conversion['success'] else "✗"
            result += f"║  {i}. {status} {str(conversion['input']):<60} ║\n"
            result += f"║     → {str(conversion['output']):<60} ║\n"
        
        result += f"""║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return result


class ConversionHistory:
    """Maintain history of conversions"""
    
    def __init__(self):
        self.history = []
    
    def add_entry(self, input_tuple, output_list, timestamp=None):
        """Add entry to history"""
        if timestamp is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        entry = {
            'timestamp': timestamp,
            'input': input_tuple,
            'output': output_list,
            'input_type': type(input_tuple).__name__,
            'output_type': type(output_list).__name__
        }
        
        self.history.append(entry)
    
    def display_history(self):
        """Display conversion history"""
        if not self.history:
            return f"{Color.YELLOW}No conversion history available!{Color.END}"
        
        display = f"""
{Color.BOLD}{Color.BLUE}
╔═══════════════════════════════════════════════════════════════════╗
║                  CONVERSION HISTORY                                ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
"""
        
        for i, entry in enumerate(self.history, 1):
            display += f"║  {i}. [{entry['timestamp']}]{' '*(37-len(entry['timestamp']))} ║\n"
            display += f"║     Input: {str(entry['input']):<58} ║\n"
            display += f"║     Output: {str(entry['output']):<57} ║\n"
            display += f"║     Type: {entry['input_type']} → {entry['output_type']}{' '*(45-len(entry['input_type'])-len(entry['output_type']))} ║\n"
            display += f"║                                                                   ║\n"
        
        display += f"""╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return display
    
    def export_history(self, filename):
        """Export history to JSON"""
        try:
            # Convert tuples to strings for JSON serialization
            serializable_history = []
            for entry in self.history:
                serializable_history.append({
                    'timestamp': entry['timestamp'],
                    'input': str(entry['input']),
                    'output': str(entry['output']),
                    'input_type': entry['input_type'],
                    'output_type': entry['output_type']
                })
            
            with open(filename, 'w') as f:
                json.dump(serializable_history, f, indent=2)
            
            return True, f"History exported to {filename}"
        except Exception as e:
            return False, f"Export error: {str(e)}"
    
    def clear_history(self):
        """Clear history"""
        self.history = []
        return "History cleared!"


class ConversionComparator:
    """Compare different conversion methods"""
    
    @staticmethod
    def compare_methods(input_tuple):
        """Compare different conversion methods"""
        results = {}
        
        # Method 1: list() function
        start = datetime.now()
        result1 = list(input_tuple)
        time1 = (datetime.now() - start).total_seconds()
        results['list()'] = {'result': result1, 'time': time1}
        
        # Method 2: List comprehension
        start = datetime.now()
        result2 = [x for x in input_tuple]
        time2 = (datetime.now() - start).total_seconds()
        results['List Comprehension'] = {'result': result2, 'time': time2}
        
        # Method 3: extend() method
        start = datetime.now()
        result3 = []
        result3.extend(input_tuple)
        time3 = (datetime.now() - start).total_seconds()
        results['extend()'] = {'result': result3, 'time': time3}
        
        # Method 4: * operator
        start = datetime.now()
        result4 = [*input_tuple]
        time4 = (datetime.now() - start).total_seconds()
        results['* operator'] = {'result': result4, 'time': time4}
        
        return results
    
    @staticmethod
    def display_comparison(comparison_results):
        """Display comparison results"""
        display = f"""
{Color.BOLD}{Color.YELLOW}
╔═══════════════════════════════════════════════════════════════════╗
║          CONVERSION METHOD COMPARISON                              ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  Method Name                    Time (seconds)      Efficiency   ║
╠═══════════════════════════════════════════════════════════════════╣
║
"""
        
        # Find fastest method
        fastest_method = min(comparison_results.items(), key=lambda x: x[1]['time'])
        fastest_time = fastest_method[1]['time']
        
        for method_name, method_data in comparison_results.items():
            time_taken = method_data['time']
            efficiency = (fastest_time / time_taken) * 100 if time_taken > 0 else 0
            
            display += f"║  {method_name:<27} {time_taken:.10f}{' '*(16-len(f'{time_taken:.10f}'))} {efficiency:.1f}%{' '*(22)} ║\n"
        
        display += f"""║                                                                   ║
║  Note: Fastest method = 100% efficiency                           ║
║        All times are in seconds (higher may vary)                 ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
        """
        return display


# ============= MAIN MENU INTERFACE =============

def display_main_menu():
    """Display main menu"""
    print(f"""
{Color.BOLD}{Color.CYAN}
╔═══════════════════════════════════════════════════════════════════╗
║         TUPLE TO LIST CONVERTER - OOP IMPLEMENTATION              ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  1. Basic Tuple to List Conversion                                ║
║  2. Nested Tuple to List Conversion                               ║
║  3. Advanced Conversion with Analysis                             ║
║  4. Batch Conversion                                              ║
║  5. Compare Conversion Methods                                    ║
║  6. View Conversion History                                       ║
║  7. Export History to JSON                                        ║
║  8. Clear History                                                 ║
║  9. Pre-defined Examples                                          ║
║  10. Custom Tuple Conversion                                      ║
║  11. Exit                                                         ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
    """)


def show_examples():
    """Show example tuples"""
    print(f"""
{Color.BOLD}{Color.GREEN}
╔═══════════════════════════════════════════════════════════════════╗
║                  EXAMPLE TUPLES                                    ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  1. Simple integers:    (1, 2, 3, 4, 5)                           ║
║  2. Mixed types:        (1, 'hello', 3.14, True)                  ║
║  3. Strings:            ('apple', 'banana', 'cherry')             ║
║  4. Empty tuple:        ()                                        ║
║  5. Single element:     (42,)                                     ║
║  6. Floats:             (1.5, 2.7, 3.14)                          ║
║  7. Nested:             ((1, 2), (3, 4), (5, 6))                  ║
║  8. Complex nested:     (1, (2, 3), (4, (5, 6)))                  ║
║  9. With None:          (1, None, 3, None, 5)                     ║
║  10. Boolean:           (True, False, True)                       ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
    """)


# ============= MAIN PROGRAM =============

def main():
    """Main program"""
    
    history = ConversionHistory()
    
    print(f"""
{Color.BOLD}{Color.HEADER}
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║           WELCOME TO TUPLE TO LIST CONVERTER                      ║
║                   Using OOP Concepts                              ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
{Color.END}
    """)
    
    while True:
        display_main_menu()
        
        try:
            choice = input(f"{Color.BLUE}Enter your choice (1-11): {Color.END}").strip()
            
            if choice == '1':
                # Basic conversion
                print(f"\n{Color.CYAN}Enter tuple elements separated by commas (e.g., 1,2,3){Color.END}")
                print("For strings, use quotes (e.g., 'apple','banana')")
                print("For mixed types (e.g., 1,'hello',3.14)")
                
                input_str = input(f"{Color.GREEN}Enter tuple elements: {Color.END}").strip()
                
                try:
                    # Parse input
                    elements = []
                    for item in input_str.split(','):
                        item = item.strip()
                        # Try to convert to number
                        try:
                            if '.' in item:
                                elements.append(float(item))
                            else:
                                elements.append(int(item))
                        except ValueError:
                            # Check if it's a string with quotes
                            if (item.startswith("'") and item.endswith("'")) or (item.startswith('"') and item.endswith('"')):
                                elements.append(item[1:-1])
                            else:
                                # Check for boolean
                                if item.lower() == 'true':
                                    elements.append(True)
                                elif item.lower() == 'false':
                                    elements.append(False)
                                else:
                                    elements.append(item)
                    
                    input_tuple = tuple(elements)
                    converter = TupleToListConverter(input_tuple)
                    success, message = converter.convert()
                    
                    print(converter.display_result())
                    
                    if success:
                        history.add_entry(input_tuple, converter.output_data)
                    else:
                        print(f"{Color.RED}{message}{Color.END}")
                
                except Exception as e:
                    print(f"{Color.RED}✗ Error parsing input: {str(e)}{Color.END}")
            
            elif choice == '2':
                # Nested conversion
                print(f"\n{Color.CYAN}Enter nested tuple (e.g., ((1,2),(3,4))): {Color.END}")
                
                input_str = input(f"{Color.GREEN}Enter nested tuple: {Color.END}").strip()
                
                try:
                    input_tuple = eval(input_str)
                    
                    if not isinstance(input_tuple, tuple):
                        print(f"{Color.RED}✗ Input is not a tuple!{Color.END}")
                        continue
                    
                    converter = TupleToListConverter(input_tuple)
                    success, message = converter.convert_nested()
                    
                    print(f"\n{Color.BOLD}{Color.GREEN}")
                    print("╔═══════════════════════════════════════════════════════════════════╗")
                    print("║              NESTED TUPLE TO LIST CONVERSION                      ║")
                    print("╠═══════════════════════════════════════════════════════════════════╣")
                    print(f"║  Input (Tuple):   {str(input_tuple):<52} ║")
                    print(f"║  Output (List):   {str(converter.output_data):<52} ║")
                    print(f"║  Status: {message:<58} ║")
                    print("╚═══════════════════════════════════════════════════════════════════╝")
                    print(f"{Color.END}\n")
                    
                    if success:
                        history.add_entry(input_tuple, converter.output_data)
                
                except Exception as e:
                    print(f"{Color.RED}✗ Error: {str(e)}{Color.END}")
            
            elif choice == '3':
                # Advanced conversion
                print(f"\n{Color.CYAN}Enter tuple with numeric elements for analysis: {Color.END}")
                
                input_str = input(f"{Color.GREEN}Enter tuple: {Color.END}").strip()
                
                try:
                    input_tuple = eval(input_str)
                    
                    if not isinstance(input_tuple, tuple):
                        print(f"{Color.RED}✗ Input is not a tuple!{Color.END}")
                        continue
                    
                    converter = AdvancedTupleConverter(input_tuple)
                    success, message = converter.convert()
                    
                    print(converter.display_detailed_result())
                    
                    if success:
                        history.add_entry(input_tuple, converter.output_data)
                
                except Exception as e:
                    print(f"{Color.RED}✗ Error: {str(e)}{Color.END}")
            
            elif choice == '4':
                # Batch conversion
                print(f"\n{Color.CYAN}BATCH CONVERSION{Color.END}")
                print("Enter multiple tuples (one per line, enter 'done' when finished):\n")
                
                batch = BatchConverter()
                count = 1
                
                while True:
                    input_str = input(f"{Color.GREEN}Tuple {count}: {Color.END}").strip()
                    
                    if input_str.lower() == 'done':
                        break
                    
                    try:
                        input_tuple = eval(input_str)
                        
                        if not isinstance(input_tuple, tuple):
                            print(f"{Color.RED}✗ Not a tuple, skipping...{Color.END}")
                            continue
                        
                        batch.add_conversion(input_tuple)
                        count += 1
                    
                    except Exception as e:
                        print(f"{Color.RED}✗ Error: {str(e)}{Color.END}")
                
                if batch.conversions:
                    print(batch.display_batch_results())
                    for conversion in batch.conversions:
                        if conversion['success']:
                            history.add_entry(conversion['input'], conversion['output'])
            
            elif choice == '5':
                # Compare methods
                print(f"\n{Color.CYAN}Enter tuple for method comparison: {Color.END}")
                
                input_str = input(f"{Color.GREEN}Enter tuple: {Color.END}").strip()
                
                try:
                    input_tuple = eval(input_str)
                    
                    if not isinstance(input_tuple, tuple):
                        print(f"{Color.RED}✗ Input is not a tuple!{Color.END}")
                        continue
                    
                    comparison = ConversionComparator.compare_methods(input_tuple)
                    print(ConversionComparator.display_comparison(comparison))
                
                except Exception as e:
                    print(f"{Color.RED}✗ Error: {str(e)}{Color.END}")
            
            elif choice == '6':
                # View history
                print(history.display_history())
            
            elif choice == '7':
                # Export history
                filename = input(f"{Color.GREEN}Enter filename (without extension): {Color.END}").strip()
                
                if filename:
                    filename = f"{filename}.json"
                    success, message = history.export_history(filename)
                    
                    if success:
                        print(f"\n{Color.GREEN}✓ {message}{Color.END}\n")
                    else:
                        print(f"\n{Color.RED}✗ {message}{Color.END}\n")
            
            elif choice == '8':
                # Clear history
                confirm = input(f"{Color.YELLOW}Are you sure? (yes/no): {Color.END}").strip().lower()
                
                if confirm == 'yes':
                    message = history.clear_history()
                    print(f"\n{Color.GREEN}✓ {message}{Color.END}\n")
            
            elif choice == '9':
                # Examples
                show_examples()
                
                example_choice = input(f"{Color.GREEN}Choose example (1-10) or 'skip': {Color.END}").strip()
                
                examples = [
                    (1, 2, 3, 4, 5),
                    (1, 'hello', 3.14, True),
                    ('apple', 'banana', 'cherry'),
                    (),
                    (42,),
                    (1.5, 2.7, 3.14),
                    ((1, 2), (3, 4), (5, 6)),
                    (1, (2, 3), (4, (5, 6))),
                    (1, None, 3, None, 5),
                    (True, False, True)
                ]
                
                if example_choice != 'skip':
                    try:
                        idx = int(example_choice) - 1
                        if 0 <= idx < len(examples):
                            input_tuple = examples[idx]
                            converter = TupleToListConverter(input_tuple)
                            success, message = converter.convert()
                            
                            print(converter.display_result())
                            
                            if success:
                                history.add_entry(input_tuple, converter.output_data)
                        else:
                            print(f"{Color.RED}✗ Invalid example number!{Color.END}")
                    except ValueError:
                        print(f"{Color.RED}✗ Invalid input!{Color.END}")
            
            elif choice == '10':
                # Custom tuple
                print(f"\n{Color.CYAN}CUSTOM TUPLE CONVERSION{Color.END}")
                print("Methods:")
                print("1. Enter as string (e.g., (1,2,3))")
                print("2. Enter elements manually")
                
                method = input(f"{Color.GREEN}Choose method (1 or 2): {Color.END}").strip()
                
                if method == '1':
                    input_str = input(f"{Color.GREEN}Enter tuple: {Color.END}").strip()
                    
                    try:
                        input_tuple = eval(input_str)
                        
                        if not isinstance(input_tuple, tuple):
                            print(f"{Color.RED}✗ Input is not a tuple!{Color.END}")
                            continue
                        
                        converter = TupleToListConverter(input_tuple)
                        success, message = converter.convert()
                        
                        print(converter.display_result())
                        
                        if success:
                            history.add_entry(input_tuple, converter.output_data)
                    
                    except Exception as e:
                        print(f"{Color.RED}✗ Error: {str(e)}{Color.END}")
                
                elif method == '2':
                    print("Enter elements (press Enter with empty input to finish):\n")
                    
                    elements = []
                    count = 1
                    
                    while True:
                        elem = input(f"{Color.GREEN}Element {count}: {Color.END}").strip()
                        
                        if not elem:
                            break
                        
                        elements.append(elem)
                        count += 1
                    
                    if elements:
                        input_tuple = tuple(elements)
                        converter = TupleToListConverter(input_tuple)
                        success, message = converter.convert()
                        
                        print(converter.display_result())
                        
                        if success:
                            history.add_entry(input_tuple, converter.output_data)
            
            elif choice == '11':
                # Exit
                print(f"\n{Color.BOLD}{Color.GREEN}")
                print("╔═══════════════════════════════════════════════════════════════════╗")
                print("║    Thank you for using Tuple to List Converter!                   ║")
                print("║    Goodbye! 👋                                                    ║")
                print("╚═══════════════════════════════════════════════════════════════════╝")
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