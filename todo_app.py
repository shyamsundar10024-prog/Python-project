Task_list = []

def add_task():
    task_title = input("Enter task title: ")
    description = input("Enter task description: ")
    task = {"title":task_title , "description":description, "status":"Pending"}
    Task_list.append(task)
    print("Task added!")


def view_tasks():
    if len(Task_list)==0:
        print("No tasks found")
    else:
        print("\n--- My Tasks ---")
        n=1
        for t in Task_list:
            print(n, ".", t["title"], "-", t["description"], "(state = ",t["status"], ")")
            n+=1

def view_pending_tasks():
    print("\n--- Pending Tasks ---")
    flag = False

    for t in Task_list:
        if t["status"] == "Pending":
            print(t["title"], "-", t["description"])
            flag = True

    if flag == False:
        print("No pending tasks!")


def update_task():
    view_tasks()
    if len(Task_list) > 0:
        task_num = int(input("Enter task number to update : "))
        index = task_num -1
        if index >=0 and index < len(Task_list):
            new_title = input("Enter new title")
            new_description = input("Enter new description: ")

            Task_list[index]["title"] = new_title
            Task_list[index]["description"] = new_description
            print("Task updated!")
        else:
            print("Invalid task number")


def mark_completed():
    view_tasks()
    if len(Task_list) > 0:
        task_num = int(input("Enter task number to mark completed: "))
        index = task_num -1
        if index >=0 and index < len(Task_list):
            Task_list[index]["status"] = "Completed"
            print("Task marked as completed!")
        else:
            print("Invalid task number")

def delete_task():
    view_tasks()
    if len(Task_list) > 0:
        task_num = int(input("Enter task number to mark completed: "))
        index = task_num -1

        if index >=0 and index < len(Task_list):
                Task_list.pop(index)
                print("Task deleted!")
        else:
                print("Invalid task number")

def main():
    while True:
        print("\n====== TO-DO MENU ===========")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Pending Tasks")
        print("4. Update Task")
        print("5. Mark Task as Completed")
        print("6. Delete Task")
        print("7. Exit")

        choice = input("Enter the Option:")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            update_task()
        elif choice == "5":
            mark_completed()
        elif choice == "6":
            delete_task()
        elif choice == "7":
            print("Thank you , Have a nice day !!")
            break
        else:
            print("Invalid choice. Please enter 1 to 7")




if __name__ == "__main__":
    main()