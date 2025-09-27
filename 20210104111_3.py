import os

def create_sample_file(filename):
    """Create a sample students.txt file if it doesn't exist."""
    if not os.path.exists(filename):
        with open(filename, 'w') as file:
            file.write("Alice\tCS\t3.2\n")
            file.write("Bob\tEE\t3.4\n")
            file.write("Charlie\tME\t3.5\n")
        print(f"{filename} created with sample data.")
    else:
        print(f"{filename} already exists.")

def read_file_to_dict(filename):
    """Read file and store data in a dictionary."""
    student_dict = {}
    if not os.path.exists(filename):
        raise FileNotFoundError(f"The file {filename} does not exist.")
        
    with open(filename, 'r') as file:
        for line in file:
            # Split the line by spaces
            data = line.strip().split()
            if len(data) != 3:
                print(f"Skipping line: {line.strip()} - Incorrect format")
                continue
            name, dept, cgpa = data
            student_dict[name] = [dept, float(cgpa)]
    return student_dict

def modify_cgpa(student_dict, modifications):
    """Modify CGPA values in the dictionary."""
    for name, new_cgpa in modifications.items():
        if name in student_dict:
            student_dict[name][1] = new_cgpa
    return student_dict

def write_dict_to_file(filename, student_dict):
    """Write updated dictionary back to the file."""
    with open(filename, 'w') as file:
        for name, (dept, cgpa) in student_dict.items():
            file.write(f"{name}\t{dept}\t{cgpa}\n")

# Example usage
filename = 'students.txt'
modifications = {'Alice': 3.8, 'Bob': 3.5}

try:
    # Create sample file if it doesn't exist
    create_sample_file(filename)

    # Read the file
    student_dict = read_file_to_dict(filename)

    # Modify CGPA
    student_dict = modify_cgpa(student_dict, modifications)

    # Write back to the file
    write_dict_to_file(filename, student_dict)
    
    print(f"Successfully modified and updated {filename}")

except FileNotFoundError as e:
    print(e)
