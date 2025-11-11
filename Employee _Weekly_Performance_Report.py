# Employee Weekly Performance Report

employees = []  # List to store all employee data

# Function to calculate NPS
def calculate_nps(promoters, detractors, passive):
    total = promoters + detractors + passive
    if total == 0:
        return 0
    nps_score = ((promoters - detractors) / total) * 100
    return round(nps_score, 2)

# Function to calculate answered rate
def calculate_answered_rate(accepted, assigned):
    if assigned == 0:
        return 0
    return round((accepted / assigned) * 100, 2)

# Function to calculate performance and check targets
def performance_summary(emp):
    print("\n--- Weekly Performance Summary ---")
    print(f"Employee Name: {emp['name']}")
    print(f"Employee ID: {emp['id']}")
    print(f"Days Worked: {emp['days_worked']}")
    print(f"NPS Score: {emp['nps_score']}%")
    print(f"Answered Rate: {emp['answered_rate']}%")
    print(f"AHT: {emp['aht']} sec")
    print(f"Transfer Rate: {emp['transfer_rate']}%")

    # Conditions for performance
    print("\nTarget Results:")
    if emp['nps_score'] >= 60:
        print("NPS Target Achieved")
    else:
        print("NPS Target Missed")

    if emp['answered_rate'] >= 98:
        print("Answered Rate Achieved")
    else:
        print("Answered Rate Missed")

    if emp['aht'] <= 950:
        print("AHT Target Achieved")
    else:
        print("AHT Target Missed")

# Function to add employee data
def add_employee():
    try:
        name = input("Enter Employee Name: ")
        emp_id = int(input("Enter Employee ID: "))
        days_worked = int(input("Enter Days Worked This Week: "))
        promoters = int(input("Enter Number of Promoters: "))
        detractors = int(input("Enter Number of Detractors: "))
        passive = int(input("Enter Number of Passive Feedbacks: "))
        assigned = int(input("Enter Number of Chats Assigned: "))
        accepted = int(input("Enter Number of Chats Accepted: "))
        aht = float(input("Enter Average Handling Time (in seconds): "))
        transfer_rate = float(input("Enter Transfer Rate (%): "))

        # Calculations
        nps_score = calculate_nps(promoters, detractors, passive)
        answered_rate = calculate_answered_rate(accepted, assigned)

        emp = {
            "name": name,
            "id": emp_id,
            "days_worked": days_worked,
            "nps_score": nps_score,
            "answered_rate": answered_rate,
            "aht": aht,
            "transfer_rate": transfer_rate
        }
        employees.append(emp)
        print(f"\n Data added successfully for {name}!")

    except ValueError:
        print("Invalid input! Please enter correct numeric values.")

# Function to view all employees
def view_employees():
    if not employees:
        print("No records found!")
        return

    print("\n--- Weekly Employee Report ---")
    for emp in employees:
        performance_summary(emp)

# Function to save data to a file
def save_to_file():
    with open("employee_report.txt", "w") as f:
        for emp in employees:
            line = f"{emp['name']},{emp['id']},{emp['days_worked']},{emp['nps_score']},{emp['answered_rate']},{emp['aht']},{emp['transfer_rate']}\n"
            f.write(line)
    print("Data saved successfully to employee_report.txt")

# Function to load data from file
def load_from_file():
    try:
        with open("employee_report.txt", "r") as f:
            employees.clear()
            for line in f:
                data = line.strip().split(",")
                if len(data) == 7:
                    name, eid, days, nps, ans, aht, tr = data
                    emp = {
                        "name": name,
                        "id": int(eid),
                        "days_worked": int(days),
                        "nps_score": float(nps),
                        "answered_rate": float(ans),
                        "aht": float(aht),
                        "transfer_rate": float(tr)
                    }
                    employees.append(emp)
        print("Data loaded successfully!")
    except FileNotFoundError:
        print("employee_report.txt not found. Please save data first.")

# Menu system
def menu():
    while True:
        print("\n===== Employee Weekly Performance Menu =====")
        print("1. Add Employee Data")
        print("2. View All Employees")
        print("3. Save Data to File")
        print("4. Load Data from File")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            save_to_file()
        elif choice == "4":
            load_from_file()
        elif choice == "5":
            print("Exiting program. Have a great day!")
            break
        else:
            print("Invalid choice! Try again.")

# Run the program
menu()
