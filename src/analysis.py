def get_top_performer(employees):
    return max(employees, key=lambda e: e.rating)

def average_hours(employees):
    return sum(e.hours_worked for e in employees) / len(employees)

def average_tasks(employees):
    return sum(e.tasks_completed for e in employees) / len(employees)