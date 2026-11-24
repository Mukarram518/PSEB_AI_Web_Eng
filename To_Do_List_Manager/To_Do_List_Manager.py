#  ====== To_Do_List_Manager  ======
    
tasks = []

while True:
    Input_From_User=input("\n Enter (1) for Add Task \n Enter (2) for view Task \n Enter (3) for Update Task \n Enter (4) for Delete Task  \n Enter (5) for Exit : ")

    if Input_From_User=="1":
        task=input("\n Enter your task: ")
        tasks.append("[]"+task)
        print(" Task added successfully!")

    elif Input_From_User=="2":

        if not tasks:
            print("\n No tasks available.")
        else:
            print("\n Tasks:\n")
            for i in range(len(tasks)):
                print(f" {i+1}.{tasks[i]}")

    elif Input_From_User=="3":
        print("\n")
        for index,task in enumerate(tasks,start=1):
            print(f" {index}.{task}")

        
        while True:
            try:
                Update=int(input("\n Please select the task to update :"))
                if  Update>=1 and Update<= len(tasks):
                      old_value=tasks[Update-1]
        
                      tasks[Update-1]="[x]"+old_value[2:]
                      print("\n Task Update Successfully")
                      break
                else:
                      print("\n Enter a vaild Number")
            except ValueError:
                      print("\n That's not a valid number. Please try again.")
          



    elif Input_From_User=="4":
        if not tasks:
            print("\n No task available to delete :")
        else:
            print("\n")
            for i in range(len(tasks)):
                print(f" {i+1}.{tasks[i]}")
            while True:
               try:
                   del_input=int(input("\n Enter the Number to delete task:"))
            
                   if del_input>=1 and del_input<= len(tasks):
                       remove=tasks.pop(del_input-1)
                       print(f"\n {remove} :Remove Successfully")
                       break
                   else:
                       print("\n Enter a vaild Number")

               except ValueError:
                   print("\n That's not a valid number. Please try again.")
      

    elif Input_From_User=="5":
        break

    else:
        print("\n Enter valid Number")