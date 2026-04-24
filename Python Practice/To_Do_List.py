task=[]

#menu Bar
while(True):
    print("\n1. Add a task.")
    print("2. view all tasks.")
    print("3. delete a task.")
    print("4. Exit.")
    
    choice=int(input("Enter your choice: "))
    
    if(choice==1):
        tasks=input("enter your task: ")
        task.append(tasks)
        print("task added successfully.")
        
    elif(choice==2):
        if (len(task)==0):
            print("There is No any task.")
        else:
            print("Your Tasks: ")
            for i in task:
                print(i)
        break