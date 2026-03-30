import csv

#Saves all our database into a CSV file, so if the program crashes, the information won't be lost. 
def save_csv(students, path, include_header=True):
    """
    Save the database to a CSV file, so we can have persistence with the data.
    Parameters:
        students (list): List of dictionaries with keys 'id', 'name', 'age', 'program', 'status'.
        path (str): Path to the CSV file where inventory will be saved.
        include_header (bool): If True, write the header row to the CSV.
    Returns:
        None
    """
    if not students:
        print("The databse is empty. Nothing to save.")
        return
    try:
        with open(path, mode='w', newline='') as file:
            writer = csv.writer(file)
            
            if include_header:
                writer.writerow(['name', 'age', 'program', 'status'])
            
            for item in students:
                writer.writerow([item['name'], item['age'], item['program'], item['status']])
        
        print(f"Database saved to: {path}")
    except PermissionError:
        print(f"Permission denied: Cannot write to {path}. Please check file permissions.")


#Upload information from an external CSV file to our program (database)
def load_csv(path, students):
    """
    Load students from a CSV file into the database.

    Parameters:
        path (str): Path to the CSV file to load.
        students (list): Current students list to update/merge.

    Returns:
        None
    """
    loaded_students = []
    invalid_rows = 0

    try:
        with open(path, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            
            # Read the header
            header = next(reader, None)
            if header is None:
                print("CSV file is empty or missing header.")
                return                                                                                              
            header_lower = [h.strip().lower() for h in header]
            if header_lower != ['name', 'age', 'program', 'status']:
                print("Invalid CSV header. Expected: name, age, program, status")
                return
            
            # Read rows
            for row_number, row in enumerate(reader, start=2):
                if len(row) != 4:
                    invalid_rows += 1
                    continue
                name, age_str, program, status_str = row
                try:
                    age = int(age_str)
                    if status_str == "True": #Change status from str to bool
                        status = True
                    else: 
                        status = False
                    if name.strip() == "" or age < 0 or program.strip() == "" or status != True and False:
                        raise ValueError
                    loaded_students.append({
                        "ID" : row_number- 1,
                        "name": name.strip(),
                        "age": age,
                        "program": program,
                        "status": status
                    })
                except ValueError:
                    invalid_rows += 1
                    continue
    except FileNotFoundError:
        print(f"File not found: {path}")
        return
    except UnicodeDecodeError:
        print(f"Cannot read file due to encoding issues: {path}")
        return
    # Ask user if they want to overwrite current inventory
    if not loaded_students:
        print("No valid students were loaded from the CSV.")
        return
    to_overwrite = True
    while to_overwrite:
        choice = input("Overwrite current database? (Y/N): ").strip().upper()
        if choice in ['Y', 'N']:
            to_overwrite = False
        else:
            print("Please enter Y or N.")
    products_loaded = 0
    product_updates = 0
    if choice == 'Y':
        students.clear()
        students.extend(loaded_students)
        products_loaded = len(loaded_students)
        action = "Replaced current inventory"
    else:  # Merge
        action = "Merged with current inventory"
        existing = None
        for new_student in loaded_students:
            for s in students:
                if s['name'].lower() == new_student['name'].lower():
                    s['age'] = new_student['age']
                    s['program'] = new_student['program']
                    s['status'] = new_student['status']
                    product_updates += 1
                else:    
                    print(new_student)
                    students.append(new_student)
                    products_loaded += 1

    # Summary
    print(f"\nCSV load complete!")
    print(f"Products loaded: {products_loaded}")
    print(f"Products updates: {product_updates}")
    print(f"Invalid rows skipped: {invalid_rows}")
    print(f"Action taken: {action}\n")