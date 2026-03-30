from autentications import *


def add_student(students, identificator, name, age, program):
    """
    Add a new student to the database.

    Parameters: 
        students: list
            List where the student's information is stored.
        identificator: int
        Student unique identifier (Document ID)
        name: str
            Name of the student.
        age: int
            Age of the student.
        program: string
            Program where the student belongs to. 
    Return: None
            The function adds the student to the database.
    """
    student = {
        "ID" : identificator,
        "name" : name,
        "age" : age,
        "program" : program,
        "status" : True
    }
    
    students.append(student)
    


def show_students(students):
    """
    Displays all the students currently saved in the database.

    Parameters:
        students (list): A list of dictionaries containing the students' information.

    Return:
        None. The function prints the students information on the screen.
    
    """
    if students:
        print("This is your database at the moment: ")
        for student in students: 
            print(f"\nID: {student['ID']} | Name: {student['name']} | Age: {student['age']} | Program: {student['program']} | Status: {student['status']} |")
    else: 
        print("\nYour database is empty. Please add a student first.")  


def search_student(students, name):
    """
    Searches for a student in the databse.

    Parameters:
        students (list): List where the students information is stored.
        name (str): Name of the student to search.

    Return:
        dict or None: Returns the student dictionary if found, otherwise returns None.
    """
    for student in students: 
        if student["name"].lower() == name.lower(): 
            return student
    else:
        print("\nThe item you're looking for is not in the inventory.")
        return None 


def update_student(students, name, new_name = None, new_age = None, new_program = None, new_status = None):
    """
    Updates the name, age, program and/or status of a student in the database.

    Parameters:
        database (list): List of dictionaries containing the students' information.
        name(str): Name of the student to update.
        new_name
        new_age (float, optional): New price for the product. Defaults to None.
        new_program (int, optional): New quantity for the product. Defaults to None.
        new_status:

    Returns:
        None: The function modifies the inventory list in place. If the product is not found, it prints a message.
    """
    student_update = search_student(students, name)
    


    if student_update is None:
        return

    if new_name is not None:
        student_update["name"] = new_name
    
    if new_age is not None:
        student_update["age"] = new_age
        
    if new_program is not None: 
        student_update["program"] = new_program
        
    if new_status is not None:
        student_update["status"] = new_status

    print("Product updated successfully.")
    


def delete_student(students, name):
    """
    Deletes a student from the database.

    Parameters:
        students (list): List of dictionaries containing the students.
        name (str): Name of the students to delete 

    Returns:
        None: The function modifies the students list in place. If the product is not found, it prints a message.
    """    
    student = search_student(students, name)
    
    if not student:
        return

    confirm = input(f"\nAre you sure you want to delete the student information? (Y/N): ").upper().strip()
    if confirm == "Y":
        students.remove(student)
        print(f"Student '{name}' has been deleted successfully.")
    elif confirm == "N":
        print("Deletion canceled.")
    else:
        print("Please enter a valid input. Delition canceled.")


def menu():
    """
    Shows the menu to the user and store the selection 
    
    Parameters: None
    
    Return: The functions returns the option selected by the user (int).
    """
    is_valid = True 
    
    print("")
    print("=" * 51)
    print("|", "Welcome to your Riwi student management system!", "|")
    print("=" * 51)
    print("""
    Menu: 
    1. Add a student
    2. Show all the students in the database 
    3. Search a student 
    4. Update a student 
    5. Delete a student  
    6. Save CSV
    7. Upload CSV    
    8. Exit
    """
    )
    
    while is_valid:
        option_selected = positive_integer("Please enter the option or action you want to select: ")
        
        if 1 <= option_selected >= 9:
            print("The value entered is out of the range. The input must be within 1 to 9. ")
        else:
            return option_selected
    