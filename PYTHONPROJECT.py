#	Employee Management System
#	Class: Employee (ID, name, department, salary).
#	Store all employee data in a .txt file with search and update options.

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def __str__(self):
        return f"{self.emp_id},{self.name},{self.department},{self.salary}"

def add():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    departmhent = input("Enter Department: ")
    salary = input("Enter Salary: ")
    employee = Employee(emp_id, name, department, salary)
    with open('employees.txt', 'a') as file:
        file.write(str(employee) + '\n')

def search(emp_id):
    with open('employees.txt', 'r') as file:
        for line in file:
            if line.startswith(emp_id):
                return line.strip()
    return None

def update(emp_id):
    employee_data = search(emp_id)
    if employee_data:
        employee_details = employee_data.split(',')
        name, department, salary = employee_details[1], employee_details[2], employee_details[3]
        
        print(f"Current details - Name: {name}, Department: {department}, Salary: {salary}")
        choice = input("What do you want to update? (name/department/salary/all): ").lower()
        
        if choice == 'name':
            name = input("Enter new name: ")
        elif choice == 'department':
            department = input("Enter new department: ")
        elif choice == 'salary':
            salary = input("Enter new salary: ")
        elif choice == 'all':
            name = input("Enter new name: ")
            department = input("Enter new department: ")
            salary = input("Enter new salary: ")
        
        updated = Employee(emp_id, name, department, salary)
        with open('employees.txt', 'r') as file:
            lines = file.readlines()
        
        with open('employees.txt', 'w') as file:
            for line in lines:
                if line.startswith(emp_id):
                    file.write(str(updated) + '\n')
                else:
                    file.write(line)
        print("Employee updated successfully.")
    else:
        print("Employee ID not found.")


def main():
    while True:
        choice = input("(Enter the option from 1 to 5 only)\nDo you want to\n(1) Add Employee, \n(2) Search Employee, \n(3) Update Employee,\n(4)View total employee data, \n(5) Exit: ")
        if choice == '1':
            add()
        elif choice == '2':
            emp_id = input("Enter Employee ID to search: ")
            result = search(emp_id)
            if result:
                print("Employee Found:", result)
            else:
                print("Employee not found.")
        elif choice == '3':
            emp_id = input("Enter Employee ID to update: ")
            update(emp_id)
        elif choice == '4':
            with open('employees.txt','r') as file:
                view = file.readlines()
                print(view)
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

