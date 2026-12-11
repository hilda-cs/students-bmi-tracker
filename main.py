from .calculation import calculate_bmi, get_bmi_status
from .storage import load_students_from_file, save_students_to_file
from .visualization import plot_class_health

from .calculation import calculate_bmi, get_bmi_status
from .storage import save_students_to_file

"""Interactive student record operations."""

def add_student(students):
    print(" --- Add New Student ---")

    # 1. Manual ID Entry with validation
    while True:
        try:
            student_id = int(input("Enter Student ID: ").strip())
            # Check duplicate ID
            if any(i["ID"] == student_id for i in students):
                print("A student with this ID already exists. Try another ID.")
                continue
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.")

    # 2. Name Entry
    while True:
        name = input("Enter Student Name: ").strip()
        if name:
            break
        print("Name cannot be empty! .")

    # 3. Gender Selection 
    while True:
        print("Select Gender:")
        print("1. Female")
        print("2. Male")
        gender_choice = input("Enter choice (1 or 2): ").strip()
        if gender_choice == "1" :
            gender = "Female"
            break
        elif gender_choice == "2" :
            gender = "Male"
            break
        else:
            print("Invalid Choice! Please enter 1 or 2.")
            return

    # 4. Age Entry with strict validation (<2 and >65 exclusion)
    while True:
        try:
            age = int(input("Enter Age (in full years): ").strip())
            if age < 2:
                print("BMI is not clinically defined for children under 2 years old‍.")
                return
            elif age > 65:
                print("BMI is not clinically suitable for individuals over 65 years old.")
                return
            break
        except ValueError:
            print("Invalid Age! Please enter a valid whole number.")

    # 5. Height Entry (cm) & Weight Entry (kg)
    try:
        height = float(input("Enter Height in cm : ").strip())
            
        weight = float(input("Enter Weight in kg : ").strip())
    except ValueError:
        print("Invalid number! Please enter a Digit number")
        return
            

    # 7. BMI Calculation and Status assignment
    bmi = calculate_bmi(weight, height)
    status = get_bmi_status(bmi)

    new_student = {
        "ID": student_id,
        "Name": name,
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "BMI": bmi,
        "Status": status
    }

    students.append(new_student)
    save_students_to_file(students)
    print(f"Student '{name}' added successfully! Calculated BMI: {bmi} ({status})")

def view_students(students):
    print(" --- Student Records --- ")
    if not students:
        print(" No student records found ")
        return

    print("-" * 88)
    print(f"{'ID':<6} {'Name':<18} {'Gender':<8} {'Age':<5} {'Height(cm)':<11} {'Weight(kg)':<12} {'BMI (Status)'}")
    print("-" * 88)

    for i in students:
        health_tag = "[Healthy range]" if i["Status"] == "Healthy weight" else "[Outside healthy range]"
        bmi_display = f"{i['BMI']} {health_tag}"
        print(f"{i['ID']:<6} {i['Name']:<18} {i['Gender']:<8} {i['Age']:<5} {i['Height']:<11.2f} {i['Weight']:<12.1f} {bmi_display}")
    print("-" * 88)

def search_student(students):
    print("--- Search Student ---")
    if not students:
        print(" No records available to search ")
        return

    while True:
        try:
            student_id = int(input("Enter Student ID to search: ").strip())
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.")

    for i in students:
        if i["ID"] == student_id:
            health_tag = "[Healthy range]" if i["Status"] == "Healthy weight" else "[Outside healthy range]"
            print("Student Found:")
            print(f"ID:     {i['ID']}")
            print(f"Name:   {i['Name']}")
            print(f"Gender: {i['Gender']}")
            print(f"Age:    {i['Age']}")
            print(f"Height: {i['Height']} cm")
            print(f"Weight: {i['Weight']} kg")
            print(f"BMI:    {i['BMI']} {health_tag}")
            print(f"Status: {i['Status']}")
            return

    print(" Student not found with that ID ")

def delete_student(students):
    print("--- Delete Student ---")
    if not students:
        print("No records available to delete.")
        return

    while True:
        try:
            student_id = int(input("Enter Student ID to delete: ").strip())
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.") 
            
    for i in range(len(students)):
        if students[i]["ID"] == student_id:
            removed = students.pop(i)
            save_students_to_file(students)
            print(f"Student '{removed['Name']}' (ID: {student_id}) deleted successfully.")
            return

    print(" Student not found with that ID ")


from .storage import load_students_from_file
from .visualization import plot_class_health

from .calculation import calculate_bmi, get_bmi_status
from .storage import save_students_to_file

"""Interactive student record operations."""

def add_student(students):
    print(" --- Add New Student ---")

    # 1. Manual ID Entry with validation
    while True:
        try:
            student_id = int(input("Enter Student ID: ").strip())
            # Check duplicate ID
            if any(i["ID"] == student_id for i in students):
                print("A student with this ID already exists. Try another ID.")
                continue
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.")

    # 2. Name Entry
    while True:
        name = input("Enter Student Name: ").strip()
        if name:
            break
        print("Name cannot be empty! .")

    # 3. Gender Selection 
    while True:
        print("Select Gender:")
        print("1. Female")
        print("2. Male")
        gender_choice = input("Enter choice (1 or 2): ").strip()
        if gender_choice == "1" :
            gender = "Female"
            break
        elif gender_choice == "2" :
            gender = "Male"
            break
        else:
            print("Invalid Choice! Please enter 1 or 2.")
            return

    # 4. Age Entry with strict validation (<2 and >65 exclusion)
    while True:
        try:
            age = int(input("Enter Age (in full years): ").strip())
            if age < 2:
                print("BMI is not clinically defined for children under 2 years old‍.")
                return
            elif age > 65:
                print("BMI is not clinically suitable for individuals over 65 years old.")
                return
            break
        except ValueError:
            print("Invalid Age! Please enter a valid whole number.")

    # 5. Height Entry (cm) & Weight Entry (kg)
    try:
        height = float(input("Enter Height in cm : ").strip())
            
        weight = float(input("Enter Weight in kg : ").strip())
    except ValueError:
        print("Invalid number! Please enter a Digit number")
        return
            

    # 7. BMI Calculation and Status assignment
    bmi = calculate_bmi(weight, height)
    status = get_bmi_status(bmi)

    new_student = {
        "ID": student_id,
        "Name": name,
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "BMI": bmi,
        "Status": status
    }

    students.append(new_student)
    save_students_to_file(students)
    print(f"Student '{name}' added successfully! Calculated BMI: {bmi} ({status})")

def view_students(students):
    print(" --- Student Records --- ")
    if not students:
        print(" No student records found ")
        return

    print("-" * 88)
    print(f"{'ID':<6} {'Name':<18} {'Gender':<8} {'Age':<5} {'Height(cm)':<11} {'Weight(kg)':<12} {'BMI (Status)'}")
    print("-" * 88)

    for i in students:
        health_tag = "[Healthy range]" if i["Status"] == "Healthy weight" else "[Outside healthy range]"
        bmi_display = f"{i['BMI']} {health_tag}"
        print(f"{i['ID']:<6} {i['Name']:<18} {i['Gender']:<8} {i['Age']:<5} {i['Height']:<11.2f} {i['Weight']:<12.1f} {bmi_display}")
    print("-" * 88)

def search_student(students):
    print("--- Search Student ---")
    if not students:
        print(" No records available to search ")
        return

    while True:
        try:
            student_id = int(input("Enter Student ID to search: ").strip())
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.")

    for i in students:
        if i["ID"] == student_id:
            health_tag = "[Healthy range]" if i["Status"] == "Healthy weight" else "[Outside healthy range]"
            print("Student Found:")
            print(f"ID:     {i['ID']}")
            print(f"Name:   {i['Name']}")
            print(f"Gender: {i['Gender']}")
            print(f"Age:    {i['Age']}")
            print(f"Height: {i['Height']} cm")
            print(f"Weight: {i['Weight']} kg")
            print(f"BMI:    {i['BMI']} {health_tag}")
            print(f"Status: {i['Status']}")
            return

    print(" Student not found with that ID ")

def delete_student(students):
    print("--- Delete Student ---")
    if not students:
        print("No records available to delete.")
        return

    while True:
        try:
            student_id = int(input("Enter Student ID to delete: ").strip())
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.") 
            
    for i in range(len(students)):
        if students[i]["ID"] == student_id:
            removed = students.pop(i)
            save_students_to_file(students)
            print(f"Student '{removed['Name']}' (ID: {student_id}) deleted successfully.")
            return

    print(" Student not found with that ID ")


"""Command-line menu for Student BMI Tracker."""

def main():
    students = load_students_from_file()

    while True:
        print("*" * 40)
        print("Welcome to <<Student Health Tracker>>".center(40))
        print("*" * 40)
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Delete Student by ID")
        print("5. Plot Class Health Distribution")
        print("0. Exit")

        choice = input("Enter your choice (1-0): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            plot_class_health(students)
        elif choice == "0":
            print("Thank you!")
            break
        else:
            print("Invalid number! Please enter a number from 1 to 0.")


if __name__ == "__main__":
    main()
