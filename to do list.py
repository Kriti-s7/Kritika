#To Do List
print("WELCOME TO MY TO DO LIST")
print()

def show_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks.")
    else:
        print("\nTasks:")
        print()
        for i, t in enumerate(tasks, 1):
            print(i,".", t)
    print()

def add_task(tasks):
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!\n")


def remove_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to remove: ")) - 1
    if 0 <= num < len(tasks):
        print("Removed:", tasks.pop(num))
        print()
    else:
        print("Invalid number \n")


def save_tasks(tasks):
    f = open("tasks.txt", "w")
    for t in tasks:
        f.write(t + "\n")
    f.close()


def load_tasks():
    tasks = []
    try:
        f = open("tasks.txt", "r")
        for line in f:
            tasks.append(line.strip())
        f.close()
    except:
        pass
    return tasks


tasks = load_tasks()

while True:
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Save & Exit")

    choice = int(input("Enter your choice"))

    if choice==1:
        show_tasks(tasks)
    elif choice==2:
        add_task(tasks)
    elif choice==3:
        remove_task(tasks)
    elif choice==4:
        save_tasks(tasks)
        print("\n Tasks saved. NOW COMPLETE THEM IN A ROYAL WAY")
        break
    else:
        print("Invalid choice,try again")

