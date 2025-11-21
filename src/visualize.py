import matplotlib.pyplot as plt

def plot_tasks_vs_rating(employees):
    names = [e.name for e in employees]
    tasks = [e.tasks_completed for e in employees]
    ratings = [e.rating for e in employees]
    
    plt.figure(figsize=(10,5))
    plt.bar(names, tasks)
    plt.title("Tasks Completed by Employees")
    plt.xlabel("Employees")
    plt.ylabel("Tasks Completed")
    plt.xticks(rotation=30)
    plt.show()
    
    plt.figure(figsize=(10,5))
    plt.plot(names, ratings, marker='o')
    plt.title("Employee Ratings")
    plt.xlabel("Employee")
    plt.ylabel("Rating")
    plt.xticks(rotation=30)
    plt.show()
