task_list=[]

def add_tasks(task_list, task_name):
    task_list.append({"task_name":task_name, "completed":False})

def incomplete_tasks(task_list):
    f=filter(lambda task:not task["completed"],task_list)
    k=list(f)
    print(k)

def complete_tasks(task_list):
    res=map(lambda task:{**task,"completed":True},task_list)
    print(list(res))

def search_task(task_key,task_list): 
    f=filter(lambda task: task_key.lower() in task["name"].lower(),task_list) 
    print(list(f))

   


text="Welcome to Anshu's To do list"
print(text.center(20,'*'))
choice=input("Press 1 to enter new task, Press 2 to print incomplete tasks only, Press 3 to mark all tasks complete, Press 4 to search for a task")
add_tasks(task_list,"buy new copies")
add_tasks(task_list,"Buy groceries")
#add new task
if choice=="1":
    user_task=input("Enter a new task to be added:")
    add_tasks(task_list,user_task)
    print(task_list)

#list incomplete tasks only 
elif choice=="2":
    incomplete_tasks(task_list)

#complete all tasks 
elif choice=="3":
    complete_tasks(task_list)

#search for tasks 
elif choice=="4":
    task_key=input("Enter the task to be searched for in the list:")
    search_task(task_key,task_list)





