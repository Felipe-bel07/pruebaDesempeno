from clear import *
from funtions import *
from autentications import *
from files import *

students = []
clear()


running = True 
id_students = 0

#We created a while loop so that the program wouldn't stop until the user selected the exit option. 
while running: 
    option = menu() 
    
    #By using if/elif/else we process the user's election 
    if option == 1: #Add a student
        id_students += 1
        name = not_blank("Please enter the student name: ")
        age = positive_integer("Please enter the student age: ")
        program = not_blank("Please enter the student program: ")
        add_student(students, id_students, name, age, program)
        
        
    elif option == 2: #Shows the students
        show_students(students) 
        
    elif option == 3: #Find a specific student
        to_find = not_blank("Please enter the student name you're looking for: ")
        result = search_student(students, to_find)  
        if result:
            print(f"\nID: {result['ID']} | Name: {result['name']} | Age: {result['age']} | Program: {result['program']} | Status: {result['status']} |")

            
    elif option == 4: #Update a student information
        name = not_blank("Enter the name of the student you want to update: ")
        update_result = search_student(students, name)
        if not update_result: 
            continue
        print("1. Name")
        print("2. Age")
        print("3. Program")
        print("4. Status")
        print("5. All of above")
        to_continue = True
        while to_continue:    
            selection = positive_integer("Please confirm the information you want to update: ")
            
            if 1 <= selection <= 5:
                if selection == 1:
                    new_name = not_blank("Enter the new student name: ")
                    update_student(students, name, new_name)
                    to_continue = False
                elif selection == 2:
                    new_age = positive_integer("Enter the new student age: ")
                    update_student(students, name, None, new_age)
                    to_continue = False
                elif selection == 3:
                    new_program = not_blank("Enter the student new program: ")
                    update_student(students, name, None, None, new_program)
                    to_continue = False
                elif selection == 4: 
                    new_status = False
                    new_status = (students, name, None, None, None, new_status)
                    to_continue = False
                else:
                    new_name = not_blank("Enter the new student name: ")
                    new_age = positive_integer("Enter the new student age: ")
                    new_program = not_blank("Enter the student new program: ")
                    new_status = False
                    update_student(students, name, new_name, new_age, new_program, new_status)
                    to_continue = False
            else: 
                print("The value entered is out of the range. The input must be within 1 to 5. ")

    elif option == 5: #Delete a student from the database
        to_find = not_blank("Please enter the name of the student you want to delete: ")
        delete_student(students, to_find)
        
        
    elif option == 6: #Export our database into a csv file 
        if not students:
            print("Your database is empty. Nothing to save.")
            continue
        path = not_blank("Enter the path where you want to save the CSV (e.g., students.csv): ").strip()
        save_csv(students, path)
        
    elif option == 7: #Load a csv document to our database
        path = not_blank("Enter the path of the CSV to load (e.g., students.csv): ").strip()
        load_csv(path, students)
        
    else: #Close the program
        running = False 
