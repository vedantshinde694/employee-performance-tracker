from .storage import load_employees, save_employee
from .employee import Employee
from .analysis import get_top_performer, average_hours, average_tasks
from .visualize import plot_tasks_vs_rating


def main_menu():
    while True:
        print("\n=== Employee Performance Tracker ===")
        print("1. View all employees")
        print("2. Add employee")
        print("3. Top performer")
        print("4. Averages")
        print("5. Visualize charts")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            employees = load_employees()
            print("\n--- Employee List ---")
            for e in employees:
                print(f"Name: {e.name}, Dept: {e.department}, Hours: {e.hours_worked}, Tasks: {e.tasks_completed}, Rating: {e.rating}")

        elif choice == "2":
            name = input("Name: ")
            dept = input("Department: ")
            hours = input("Hours Worked: ")
            tasks = input("Tasks Completed: ")
            rating = input("Rating: ")

            emp = Employee(name, dept, hours, tasks, rating)
            save_employee(emp)
            print("Employee added!")

        elif choice == "3":
            employees = load_employees()
            top = get_top_performer(employees)
            print(f"\nTop Performer: {top.name} → Rating: {top.rating}")

        elif choice == "4":
            employees = load_employees()
            print("\nAverage Hours Worked:", average_hours(employees))
            print("Average Tasks Completed:", average_tasks(employees))

        elif choice == "5":
            employees = load_employees()
            plot_tasks_vs_rating(employees)

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main_menu()

            
            
         