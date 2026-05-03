# Dictionary: key = student ID8, value = student details #

students = {} 

# This is to Assign grades to students based on their marks #
def calculate_grade(marks):
    # Assign grade based on marks
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"


# Let's create a Menu Display #
def show_menu():
    print("\n===== Student Record Manager =====")
    print("1. Add Record")
    print("2. Show All Records")
    print("3. Search by ID")
    print("4. Show Statistics")
    print("5. Save Records")
    print("6. Load Records")
    print("7. Edit Record")
    print("8. Delete Record")
    print("9. Exit")


# This is for adding student data to the records #
def add_record():
    sid = input("Enter The Student ID: ")

    if sid in students:
        print("The ID already exists.")
        return

    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except:
        print("Invalid age.")
        return

    try:
        marks = float(input("Enter Marks (0-100): "))
        if not (0 <= marks <= 100):
            print("Marks must be between 0–100.")
            return
    except:
        print("Invalid marks.")
        return

    students[sid] = {
        "name": name,
        "age": age,
        "marks": marks,
        "grade": calculate_grade(marks)
    }

    print("Record has been added successfully.")


# This is for the second option to display the records #
def show_all_records():
    if not students:
        print("No records available.")
        return

    print("\n--- Student Records ---")

    # Increased column widths for proper alignment
    print("{:<10} {:<25} {:<5} {:<10} {:<6}".format(
        "ID", "Name", "Age", "Marks", "Grade"
    ))

    print("-" * 60)  # Divider line

    for sid, data in students.items():
        print("{:<10} {:<25} {:<5} {:<10} {:<6}".format(
            sid,
            data["name"],
            data["age"],
            data["marks"],
            data["grade"]
        ))

    print(f"\nTotal Students: {len(students)}")

# This is to search for any student data through their ID #
def search_record():
    sid = input("Enter Student ID: ")

    if sid in students:
        s = students[sid]
        print(f"\nFound -> Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}, Grade: {s['grade']}")
    else:
        print("Student not found.")


# This is to help calculate the statistics and values #
def show_statistics():
    if not students:
        print("No data available.")
        return

    marks_list = [s["marks"] for s in students.values()]

    print("\n--- Statistics ---")
    print("Highest Marks:", max(marks_list))
    print("Lowest Marks:", min(marks_list))
    print("Average Marks:", round(sum(marks_list) / len(marks_list), 2))


# Supoose we made a mistake in adding data for a student, this is to edit that information and fix the mistake #
def edit_record():
    sid = input("Enter Student ID to edit: ")

    if sid not in students:
        print("Student is not found or doesn't exist.")
        return

    s = students[sid]

    print("Press Enter to keep old values.")

    new_id = input(f"New ID ({sid}): ")
    new_name = input(f"New Name ({s['name']}): ")
    new_age = input(f"New Age ({s['age']}): ")
    new_marks = input(f"New Marks ({s['marks']}): ")

    # Update ID #
    if new_id and new_id not in students:
        students[new_id] = students.pop(sid)
        sid = new_id
        s = students[sid]
    elif new_id:
        print("ID already exists. Keeping the old ID.")

    if new_name:
        s["name"] = new_name

    if new_age:
        try:
            s["age"] = int(new_age)
        except:
            print("Invalid age. Keeping the old value.")

    if new_marks:
        try:
            marks = float(new_marks)
            if 0 <= marks <= 100:
                s["marks"] = marks
                s["grade"] = calculate_grade(marks)  # Update grade too
            else:
                print("Marks must be 0–100.")
        except:
            print("Invalid marks.")

    print("Record has been updated.")


# This is to delete any student's information and data #
def delete_record():
    sid = input("Enter Student ID to delete: ")

    if sid in students:
        del students[sid]
        print("Record deleted.")
    else:
        print("Student is not found.")


# This is to save the student data to a file #
def save_records():
    with open("students.txt", "w") as f:
        for sid, s in students.items():
            # Custom format (not typical CSV)
            f.write(f"ID:{sid}|Name:{s['name']}|Age:{s['age']}|Marks:{s['marks']}\n")

    print("Records saved.")


# This is to load the student data from the file #
def load_records():
    global students

    try:
        with open("students.txt", "r") as f:
            students = {}

            for line in f:
                parts = line.strip().split("|")
                data = {}

                for p in parts:
                    key, value = p.split(":")
                    data[key] = value

                sid = data["ID"]

                students[sid] = {
                    "name": data["Name"],
                    "age": int(data["Age"]),
                    "marks": float(data["Marks"]),
                    "grade": calculate_grade(float(data["Marks"]))
                }

        print("Records have been loaded.")

    except:
        print("Error in loading file.")


# This is for the main program #
def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            show_all_records()
        elif choice == "3":
            search_record()
        elif choice == "4":
            show_statistics()
        elif choice == "5":
            save_records()
        elif choice == "6":
            load_records()
        elif choice == "7":
            edit_record()
        elif choice == "8":
            delete_record()
        elif choice == "9":
            print("Now Exiting the program...")
            break
        else:
            print("Invalid choice.")


# Finally, Run the program #
main()