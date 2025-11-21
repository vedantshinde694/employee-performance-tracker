class Employee:
    def __init__(self, name, department, hours_worked, tasks_completed, rating):
        self.name = name
        self.department = department
        self.hours_worked = int(hours_worked)
        self.tasks_completed = int(tasks_completed)
        self.rating = float(rating)
        
    def to_csv_row(self):
        return f"{self.name} , {self.department} , {self.hours_worked}, {self.tasks_completed} , {self.rating}"
        