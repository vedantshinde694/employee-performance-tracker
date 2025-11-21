import csv
from .employee import Employee

data_file = "data/employees.csv"

def load_employees():
    employees = []
    with open(data_file, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if not row or len(row) < 5:
                continue
            employees.append(Employee(*row))
            
    return employees

def save_employee(emp):
    with open(data_file, 'a') as file:
        file.write(emp.to_csv_row() + "\n")