task=[]
while True:
    print("\nTO_DO LIST MENU")
    print("1. Add task")
    print("2. View task")
    print("3. Delete task")
    print("4. Exit")

    while True:
        todo=input("\nEnter your choice: ")
        if todo in ["1","2", "3", "4"]:
            break
        else:
            print("Enter a valid choice (1 to 4): ")
         
    if todo=="4":
        print("\nExiting the list.")
        break
    elif todo=="1":
        task_name=input("\nEnter the task name: ")
        task.append(task_name)
        print(f"Task '{task_name}' is added. ")

    elif todo=="2":
        if task==[]:
            print("\nNo tasks are added yet.")
        else:
            print("\nTasks to be done:")
            for i,t in enumerate(task, start=1):
                print(i, ".", t)
    
    elif todo=="3":
        if task==[]:
            print("\nNo tasks to delete.")
        else:
            print("\nTasks:")
            for i,t in enumerate(task, start=1):
                print(i, ".", t)

            while True:
                task_number=int(input("\nEnter the task number to be deleted: "))
                if 1 <= task_number <= len(task):
                    delete=task.pop(task_number-1)
                    print(f"Task '{delete}' deleted.")
                    break
                else:
                    print("\nInvalid task number.")







