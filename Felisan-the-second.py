
students = {}
appointments = []
unavailable_dates = ["2025-11-15", "2025-11-18"]
unavailable_times = ["10:00 AM", "3:00 PM"]

def register_student():
    print("\n--- Student Registration ---")
    username = input("Enter new username: ")
    password = input("Enter new password: ")
    students[username] = password
    print("Registration successful!\n")
    return username, password

def login():
    print("\n--- Log In ---")
    username = input("Username: ")
    password = input("Password: ")

    if username in students and students[username] == password:
        print("Login successful!\n")
        return True
    else:
        print("Login failed! Incorrect username or password.\n")
        return False

def set_appointment():
    print("\n--- Set Appointment Schedule ---")
    date = input("Enter appointment date (YYYY-MM-DD): ")

    if date in unavailable_dates:
        print("Date not available. Please choose another date.\n")
        return

    time = input("Enter appointment time (e.g., 10:00 AM): ")

    if time in unavailable_times:
        print("Time not available. Please choose another time.\n")
        return

    appointments.append({"date": date, "time": time})
    print("\nAppointment confirmed!")
    print(f"Date: {date}")
    print(f"Time: {time}")
    print("Thank you for using the appointment system!\n")


def admin_menu():
    while True:
        print("\n=== Admin Menu ===")
        print("1. View all students")
        print("2. View all appointments")
        print("3. Exit Admin Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Registered Students ---")
            if students:
                for student in students:
                    print(student)
            else:
                print("No students registered yet.")
        elif choice == "2":
            print("\n--- Appointments ---")
            if appointments:
                for appt in appointments:
                    print(f"Date: {appt['date']}, Time: {appt['time']}")
            else:
                print("No appointments scheduled yet.")
        elif choice == "3":
            print("Exiting Admin Menu.\n")
            break
        else:
            print("Invalid choice. Please try again.\n")


while True:
    print("=== Terminal-Based Appointment System ===")
    choice = input("Do you have an account? (yes/no/admin/exit): ").lower()

    if choice == "no":
        register_student()
    elif choice == "yes":
        if login():
            set_appointment()
    elif choice == "admin":
        admin_menu()
    elif choice == "exit":
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please type yes, no, admin, or exit.\n")
