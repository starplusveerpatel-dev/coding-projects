# File Handling Operations Program for Students

import os
import json
from datetime import datetime
from pathlib import Path

class FileHandler:
    """Class to handle various file operations"""
    
    def __init__(self):
        self.current_file = None
        self.file_content = None
        self.operations_log = []
    
    def create_new_file(self, filename, content=""):
        """Create a new file with given content"""
        try:
            with open(filename, 'w') as file:
                file.write(content)
            self.current_file = filename
            self.log_operation(f"Created new file: {filename}")
            return True, f"File '{filename}' created successfully!"
        except Exception as e:
            return False, f"Error creating file: {str(e)}"
    
    def open_file(self, filename):
        """Open and read a file"""
        try:
            with open(filename, 'r') as file:
                self.file_content = file.read()
            self.current_file = filename
            self.log_operation(f"Opened file: {filename}")
            return True, f"File '{filename}' opened successfully!"
        except FileNotFoundError:
            return False, f"File '{filename}' not found!"
        except Exception as e:
            return False, f"Error opening file: {str(e)}"
    
    def display_file_content(self):
        """Display the content of current file"""
        if self.file_content is None:
            return False, "No file opened. Please open a file first."
        
        if not self.file_content:
            return True, "[File is empty]"
        
        return True, self.file_content
    
    def write_to_file(self, content, append=False):
        """Write content to file"""
        if self.current_file is None:
            return False, "No file selected. Please open or create a file first."
        
        try:
            mode = 'a' if append else 'w'
            with open(self.current_file, mode) as file:
                file.write(content)
            
            # Update file_content in memory
            if append:
                self.file_content += content
            else:
                self.file_content = content
            
            operation_type = "Appended to" if append else "Wrote to"
            self.log_operation(f"{operation_type} file: {self.current_file}")
            return True, f"Content written to '{self.current_file}' successfully!"
        except Exception as e:
            return False, f"Error writing to file: {str(e)}"
    
    def append_to_file(self, content):
        """Append content to file"""
        return self.write_to_file(content, append=True)
    
    def read_file_lines(self):
        """Read file as lines"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            self.log_operation(f"Read lines from file: {self.current_file}")
            return True, lines
        except Exception as e:
            return False, f"Error reading lines: {str(e)}"
    
    def count_lines(self):
        """Count total lines in file"""
        if self.current_file is None:
            return False, 0, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            count = len(lines)
            self.log_operation(f"Counted lines in file: {self.current_file}")
            return True, count, f"File has {count} lines."
        except Exception as e:
            return False, 0, f"Error counting lines: {str(e)}"
    
    def count_words(self):
        """Count total words in file"""
        if self.current_file is None:
            return False, 0, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            words = len(content.split())
            self.log_operation(f"Counted words in file: {self.current_file}")
            return True, words, f"File has {words} words."
        except Exception as e:
            return False, 0, f"Error counting words: {str(e)}"
    
    def count_characters(self):
        """Count total characters in file"""
        if self.current_file is None:
            return False, 0, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            chars = len(content)
            self.log_operation(f"Counted characters in file: {self.current_file}")
            return True, chars, f"File has {chars} characters."
        except Exception as e:
            return False, 0, f"Error counting characters: {str(e)}"
    
    def search_in_file(self, search_term):
        """Search for a term in file"""
        if self.current_file is None:
            return False, [], "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            
            matches = []
            for i, line in enumerate(lines, 1):
                if search_term.lower() in line.lower():
                    matches.append((i, line.strip()))
            
            self.log_operation(f"Searched for '{search_term}' in file: {self.current_file}")
            
            if matches:
                return True, matches, f"Found {len(matches)} match(es)."
            else:
                return True, [], "No matches found."
        except Exception as e:
            return False, [], f"Error searching: {str(e)}"
    
    def replace_in_file(self, old_text, new_text):
        """Replace text in file"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            
            new_content = content.replace(old_text, new_text)
            
            with open(self.current_file, 'w') as file:
                file.write(new_content)
            
            self.file_content = new_content
            count = content.count(old_text)
            self.log_operation(f"Replaced '{old_text}' with '{new_text}' in file: {self.current_file}")
            return True, f"Replaced {count} occurrence(s) successfully!"
        except Exception as e:
            return False, f"Error replacing text: {str(e)}"
    
    def delete_line(self, line_number):
        """Delete a specific line from file"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            
            if line_number < 1 or line_number > len(lines):
                return False, f"Line number {line_number} out of range."
            
            deleted_line = lines.pop(line_number - 1)
            
            with open(self.current_file, 'w') as file:
                file.writelines(lines)
            
            self.file_content = ''.join(lines)
            self.log_operation(f"Deleted line {line_number} from file: {self.current_file}")
            return True, f"Deleted line {line_number}: {deleted_line.strip()}"
        except Exception as e:
            return False, f"Error deleting line: {str(e)}"
    
    def insert_line(self, line_number, content):
        """Insert a line at specific position"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            
            if line_number < 1 or line_number > len(lines) + 1:
                return False, f"Line number {line_number} out of range."
            
            lines.insert(line_number - 1, content + '\n')
            
            with open(self.current_file, 'w') as file:
                file.writelines(lines)
            
            self.file_content = ''.join(lines)
            self.log_operation(f"Inserted line at position {line_number} in file: {self.current_file}")
            return True, f"Inserted line at position {line_number} successfully!"
        except Exception as e:
            return False, f"Error inserting line: {str(e)}"
    
    def get_file_info(self):
        """Get file information"""
        if self.current_file is None:
            return False, {}, "No file selected."
        
        try:
            file_stat = os.stat(self.current_file)
            
            info = {
                'filename': self.current_file,
                'size': file_stat.st_size,
                'size_kb': round(file_stat.st_size / 1024, 2),
                'created': datetime.fromtimestamp(file_stat.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
                'modified': datetime.fromtimestamp(file_stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                'accessed': datetime.fromtimestamp(file_stat.st_atime).strftime("%Y-%m-%d %H:%M:%S")
            }
            
            self.log_operation(f"Retrieved file info: {self.current_file}")
            return True, info, "File information retrieved."
        except Exception as e:
            return False, {}, f"Error getting file info: {str(e)}"
    
    def delete_file(self, filename=None):
        """Delete a file"""
        file_to_delete = filename or self.current_file
        
        if file_to_delete is None:
            return False, "No file specified."
        
        try:
            os.remove(file_to_delete)
            if file_to_delete == self.current_file:
                self.current_file = None
                self.file_content = None
            self.log_operation(f"Deleted file: {file_to_delete}")
            return True, f"File '{file_to_delete}' deleted successfully!"
        except FileNotFoundError:
            return False, f"File '{file_to_delete}' not found."
        except Exception as e:
            return False, f"Error deleting file: {str(e)}"
    
    def rename_file(self, new_name):
        """Rename current file"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            os.rename(self.current_file, new_name)
            self.log_operation(f"Renamed file from '{self.current_file}' to '{new_name}'")
            self.current_file = new_name
            return True, f"File renamed to '{new_name}' successfully!"
        except Exception as e:
            return False, f"Error renaming file: {str(e)}"
    
    def copy_file(self, new_filename):
        """Copy current file"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as source:
                content = source.read()
            
            with open(new_filename, 'w') as destination:
                destination.write(content)
            
            self.log_operation(f"Copied file from '{self.current_file}' to '{new_filename}'")
            return True, f"File copied to '{new_filename}' successfully!"
        except Exception as e:
            return False, f"Error copying file: {str(e)}"
    
    def list_files(self, directory='.'):
        """List all files in directory"""
        try:
            files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
            self.log_operation(f"Listed files in directory: {directory}")
            return True, files, f"Found {len(files)} file(s)."
        except Exception as e:
            return False, [], f"Error listing files: {str(e)}"
    
    def convert_to_uppercase(self):
        """Convert file content to uppercase"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            
            uppercase_content = content.upper()
            
            with open(self.current_file, 'w') as file:
                file.write(uppercase_content)
            
            self.file_content = uppercase_content
            self.log_operation(f"Converted content to uppercase in file: {self.current_file}")
            return True, "File content converted to uppercase!"
        except Exception as e:
            return False, f"Error converting to uppercase: {str(e)}"
    
    def convert_to_lowercase(self):
        """Convert file content to lowercase"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            
            lowercase_content = content.lower()
            
            with open(self.current_file, 'w') as file:
                file.write(lowercase_content)
            
            self.file_content = lowercase_content
            self.log_operation(f"Converted content to lowercase in file: {self.current_file}")
            return True, "File content converted to lowercase!"
        except Exception as e:
            return False, f"Error converting to lowercase: {str(e)}"
    
    def reverse_file_content(self):
        """Reverse file content"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                content = file.read()
            
            reversed_content = content[::-1]
            
            with open(self.current_file, 'w') as file:
                file.write(reversed_content)
            
            self.file_content = reversed_content
            self.log_operation(f"Reversed content in file: {self.current_file}")
            return True, "File content reversed successfully!"
        except Exception as e:
            return False, f"Error reversing content: {str(e)}"
    
    def sort_lines(self):
        """Sort lines in file"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            
            sorted_lines = sorted(lines)
            
            with open(self.current_file, 'w') as file:
                file.writelines(sorted_lines)
            
            self.file_content = ''.join(sorted_lines)
            self.log_operation(f"Sorted lines in file: {self.current_file}")
            return True, "Lines sorted successfully!"
        except Exception as e:
            return False, f"Error sorting lines: {str(e)}"
    
    def remove_duplicates(self):
        """Remove duplicate lines"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file:
                lines = file.readlines()
            
            unique_lines = []
            seen = set()
            
            for line in lines:
                if line not in seen:
                    unique_lines.append(line)
                    seen.add(line)
            
            with open(self.current_file, 'w') as file:
                file.writelines(unique_lines)
            
            self.file_content = ''.join(unique_lines)
            removed = len(lines) - len(unique_lines)
            self.log_operation(f"Removed duplicates from file: {self.current_file}")
            return True, f"Removed {removed} duplicate line(s)!"
        except Exception as e:
            return False, f"Error removing duplicates: {str(e)}"
    
    def merge_files(self, filename2, output_file):
        """Merge two files"""
        if self.current_file is None:
            return False, "No file selected."
        
        try:
            with open(self.current_file, 'r') as file1:
                content1 = file1.read()
            
            with open(filename2, 'r') as file2:
                content2 = file2.read()
            
            merged_content = content1 + '\n' + content2
            
            with open(output_file, 'w') as output:
                output.write(merged_content)
            
            self.log_operation(f"Merged files '{self.current_file}' and '{filename2}' into '{output_file}'")
            return True, f"Files merged into '{output_file}' successfully!"
        except Exception as e:
            return False, f"Error merging files: {str(e)}"
    
    def log_operation(self, operation):
        """Log operation with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.operations_log.append(f"[{timestamp}] {operation}")
    
    def show_operation_log(self):
        """Display operation log"""
        if not self.operations_log:
            return "No operations performed yet."
        
        log_text = "OPERATION LOG\n" + "="*50 + "\n"
        for operation in self.operations_log:
            log_text += operation + "\n"
        
        return log_text


# Main Menu Interface
def display_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("FILE HANDLING OPERATIONS SYSTEM")
    print("="*60)
    print("\n1.  Create a New File")
    print("2.  Open an Existing File")
    print("3.  Display File Content")
    print("4.  Write/Overwrite File Content")
    print("5.  Append Content to File")
    print("6.  Read File as Lines")
    print("7.  Count Lines in File")
    print("8.  Count Words in File")
    print("9.  Count Characters in File")
    print("10. Search in File")
    print("11. Replace Text in File")
    print("12. Delete a Line")
    print("13. Insert a Line")
    print("14. Get File Information")
    print("15. Rename File")
    print("16. Copy File")
    print("17. Delete File")
    print("18. List Files in Directory")
    print("19. Convert to Uppercase")
    print("20. Convert to Lowercase")
    print("21. Reverse File Content")
    print("22. Sort Lines")
    print("23. Remove Duplicate Lines")
    print("24. Merge Two Files")
    print("25. Show Operation Log")
    print("26. Exit")
    print("="*60)


# Main Program
def main():
    """Main function"""
    handler = FileHandler()
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-26): ").strip()
            
            if choice == '1':
                # Create new file
                filename = input("Enter filename: ").strip()
                content = input("Enter initial content (or press Enter for empty): ").strip()
                success, message = handler.create_new_file(filename, content)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '2':
                # Open file
                filename = input("Enter filename: ").strip()
                success, message = handler.open_file(filename)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '3':
                # Display file content
                success, content = handler.display_file_content()
                if success:
                    print("\n" + "="*60)
                    print("FILE CONTENT:")
                    print("="*60)
                    print(content)
                    print("="*60)
                else:
                    print(f"\n✗ {content}")
            
            elif choice == '4':
                # Write to file
                content = input("Enter content to write: ").strip()
                success, message = handler.write_to_file(content, append=False)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '5':
                # Append to file
                content = input("Enter content to append: ").strip()
                success, message = handler.append_to_file(content)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '6':
                # Read lines
                success, lines = handler.read_file_lines()
                if success:
                    print("\n" + "="*60)
                    print("FILE LINES:")
                    print("="*60)
                    for i, line in enumerate(lines, 1):
                        print(f"{i}. {line.rstrip()}")
                    print("="*60)
                else:
                    print(f"\n✗ {lines}")
            
            elif choice == '7':
                # Count lines
                success, count, message = handler.count_lines()
                if success:
                    print(f"\n✓ {message}")
                else:
                    print(f"\n✗ {message}")
            
            elif choice == '8':
                # Count words
                success, count, message = handler.count_words()
                if success:
                    print(f"\n✓ {message}")
                else:
                    print(f"\n✗ {message}")
            
            elif choice == '9':
                # Count characters
                success, count, message = handler.count_characters()
                if success:
                    print(f"\n✓ {message}")
                else:
                    print(f"\n✗ {message}")
            
            elif choice == '10':
                # Search in file
                search_term = input("Enter text to search: ").strip()
                success, matches, message = handler.search_in_file(search_term)
                if success and matches:
                    print(f"\n✓ {message}")
                    print("="*60)
                    for line_no, line_content in matches:
                        print(f"Line {line_no}: {line_content}")
                    print("="*60)
                else:
                    print(f"\n{'✓' if success else '✗'} {message}")
            
            elif choice == '11':
                # Replace text
                old_text = input("Enter text to replace: ").strip()
                new_text = input("Enter replacement text: ").strip()
                success, message = handler.replace_in_file(old_text, new_text)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '12':
                # Delete line
                try:
                    line_no = int(input("Enter line number to delete: "))
                    success, message = handler.delete_line(line_no)
                    print(f"\n✓ {message}" if success else f"\n✗ {message}")
                except ValueError:
                    print("\n✗ Invalid line number!")
            
            elif choice == '13':
                # Insert line
                try:
                    line_no = int(input("Enter line number to insert at: "))
                    content = input("Enter content to insert: ").strip()
                    success, message = handler.insert_line(line_no, content)
                    print(f"\n✓ {message}" if success else f"\n✗ {message}")
                except ValueError:
                    print("\n✗ Invalid line number!")
            
            elif choice == '14':
                # Get file info
                success, info, message = handler.get_file_info()
                if success:
                    print("\n" + "="*60)
                    print("FILE INFORMATION:")
                    print("="*60)
                    for key, value in info.items():
                        print(f"{key.replace('_', ' ').title()}: {value}")
                    print("="*60)
                else:
                    print(f"\n✗ {message}")
            
            elif choice == '15':
                # Rename file
                new_name = input("Enter new filename: ").strip()
                success, message = handler.rename_file(new_name)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '16':
                # Copy file
                new_filename = input("Enter new filename for copy: ").strip()
                success, message = handler.copy_file(new_filename)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '17':
                # Delete file
                confirm = input("Are you sure you want to delete the file? (yes/no): ").strip().lower()
                if confirm == 'yes':
                    success, message = handler.delete_file()
                    print(f"\n✓ {message}" if success else f"\n✗ {message}")
                else:
                    print("\n✓ Deletion cancelled.")
            
            elif choice == '18':
                # List files
                directory = input("Enter directory (press Enter for current): ").strip() or '.'
                success, files, message = handler.list_files(directory)
                if success:
                    print(f"\n✓ {message}")
                    print("="*60)
                    for file in files:
                        print(f"- {file}")
                    print("="*60)
                else:
                    print(f"\n✗ {message}")
            
            elif choice == '19':
                # Convert to uppercase
                success, message = handler.convert_to_uppercase()
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '20':
                # Convert to lowercase
                success, message = handler.convert_to_lowercase()
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '21':
                # Reverse content
                success, message = handler.reverse_file_content()
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '22':
                # Sort lines
                success, message = handler.sort_lines()
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '23':
                # Remove duplicates
                success, message = handler.remove_duplicates()
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '24':
                # Merge files
                file2 = input("Enter second filename: ").strip()
                output_file = input("Enter output filename: ").strip()
                success, message = handler.merge_files(file2, output_file)
                print(f"\n✓ {message}" if success else f"\n✗ {message}")
            
            elif choice == '25':
                # Show operation log
                print("\n" + "="*60)
                print(handler.show_operation_log())
                print("="*60)
            
            elif choice == '26':
                # Exit
                print("\n✓ Thank you for using File Handler!")
                break
            
            else:
                print("\n✗ Invalid choice! Please enter a number between 1-26.")
        
        except KeyboardInterrupt:
            print("\n\n✓ Program terminated by user.")
            break
        except Exception as e:
            print(f"\n✗ An error occurred: {str(e)}")


# Run the program
if __name__ == "__main__":
    main()