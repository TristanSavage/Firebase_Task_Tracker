import firebase_admin
from firebase_admin import credentials, firestore
from Task import Task

# Set 'db' to be a Global variable for access within any function
global db

def initialize_cloud_link():    # Access Firebase To-Do List database via json key file; set 'db' to the firestore client
    global db
    cred = credentials.Certificate("To-Do_List.json")
    firebase_admin.initialize_app(cred)
    db = firestore.client()



def add_task(): 
    # User inputs new Task ID, and values for new Task Duration and Priority fields
    task_name = input("Enter task name: ")
    task_duration = int(input("Enter task duration in minutes: "))
    task_priority = int(input("Enter task priority (between 1 - 10): "))

    # Create new Task object with user-input values
    newTask = Task(name=task_name, duration=task_duration, priority=task_priority)

    # Create new Task document
    db.collection("Tasks").document(task_name).set(newTask.to_dict())

    print("\nTask creation successful!")

    

def update_task():
    # Collect all Task documents to prepare for display
    docs = db.collection("Tasks").stream()
    
    # Initialize list to hold document IDs
    doc_ids = []
    print()

    for i,doc in enumerate(docs):   # Iterate through each document and display it via ID
        print(f"\n    {i+1}. {doc.id}")
        
        # Append ID to list
        doc_ids.append(doc.id)

    # Receive user-input in the form of an integer matching an associated document
    task_num = int(input("\nSelect a task to update: >"))

    # Retrieve document ID according to user-input
    task_name = doc_ids[task_num-1]
    print(task_name)

    # User-input document fields guide
    print("\n     1. Task duration")
    print("     2. Task priority")
    field_num = int(input("\nWhich field would you like to update? >"))

    # Select preset field key in string form according to user-input
    if field_num == 1:
        field = "Duration"
    elif field_num == 2:
        field = "Priority"
    print(f"Selected field: {field}\n")

    # Display selected field's current value
    current_value = db.collection("Tasks").document(task_name).get().get(field)
    print(f"    Current {field}: {current_value}")

    # Enable user to input new value
    new_value = int(input(f"\nWhat is the new value of {task_name}'s {field}? >"))

    # Update selected document field's value and display it
    db.collection("Tasks").document(task_name).update({field : new_value})
    print("\nUpdate successful!")
    print(f"\n    New {field}: {new_value}\n")



def delete_task():
    # Collect all Task documents to prepare for display
    docs = db.collection("Tasks").stream()

    # Initialize list to hold document IDs
    doc_ids = []
    print()

    for i,doc in enumerate(docs):   # Iterate through each document and display it via ID
        print(f"\n    {i+1}. {doc.id}")
        doc_ids.append(doc.id)

    # Receive user-input in the form of an integer matching an associated document
    task_num = int(input("\nSelect a task to delete: >"))

    # Retrieve document ID according to user-input
    task_name = doc_ids[task_num-1]

    # Delete selected document
    db.collection("Tasks").document(task_name).delete()

    print("\nTask deletion successful!")



def show_all_tasks():
    # Collect all Task documents to prepare for display
    docs = db.collection("Tasks").stream()
    print()

    for doc in docs:    # Iterate through each document and display it via ID and field key : value pairs
        print(f"\n    {doc.id} => {doc.to_dict()}")
    print()
    
    