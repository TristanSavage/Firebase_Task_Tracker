from CloudLink import *


# Connect to Firebase db
initialize_cloud_link()


print("\nWelcome to your Cloud Database!")

# While loop to end program when user inputs a "quit" command
user_input = ""
while user_input != "5" and user_input != "Quit":
    # User-input guide
    print("\nPlease select an option!")
    print("     1. Show all Tasks")                 # Shows all Tasks according to their IDs, as well as their fields in {key : value} pairs
    print("     2. Add new Task")                   # Enables user to create a new Task with pre-specified fields
    print("     3. Update existing Task")           # Enables user to update the field values of any existing Task
    print("     4. Delete existing Task")           # Enables user to delete any existing Task, eliminating all data within its fields as well
    print("     5. (or type: Quit) End program")    # Enables user to end the program via terminal input

    # Receive user-input
    user_input = input("\n >")

    # match-case to interpret user-input
    match user_input:
        case "1":
            show_all_tasks()

        case "2":
            add_task()

        case "3":
            update_task()

        case "4":
            delete_task()
        
        case "5":
            pass

        case "Quit":
            pass

        case _:
            print("\nInvalid choice. Try 1-4. To end program, type 5 or Quit")
            
            