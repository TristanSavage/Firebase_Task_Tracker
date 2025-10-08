# Firebase Task Tracker

This program enables the user to link to a Firebase cloud database designed for tracking and displaying personal up-to-date task information. The user, following various input guides, can add, update, and delete tasks. They can query the database, having all existing tasks and associated data displayed to the terminal.


## Instructions for Build and Use

Steps to build and/or run the software:

1. Within its own .py file, write the Task class to enable the creation of local Task objects. This involves assigning base attributes such as name, duration, and priority level. Additionally, write a method within the class to return task fields (duration and priority) in the form of a dictionary. ([See Task.py](Task.py))

2. Create a separate .py file to contain all Python functions that pertain to accessing the Firebase cloud database. These include the following functions: `add_task`, `delete_task`, `update_task`, `show_all_tasks`, and `initialize_cloud_link`. ([See CloudLink.py](CloudLink.py))

3. Create the main Program.py file to organize and manage the execution of all relevant code. Within this file, create a user guide with print statements, and instruct the program to take in user-input to execute the aforementioned functions. Near the beginning of the file (just after the library imports), use the `initialize_cloud_link` function to connect to Firebase. ([See Program.py](Program.py))

4. Implement each function. `add_task` involves the use of the Task class for creating Task objects which are to be uploaded to Firebase. `update_task` and `delete_task` involve displaying task IDs via database queries for the user's information, and then making alterations to the database according to user-inputs. `show_all_tasks` queries the database and displays all tasks via ID, as well as each of the tasks fields in key : value pairs. ([See CloudLink.py](CloudLink.py))

5. For greater detail on the implementation of the steps above, refer to the linked code files themselves.

Instructions for using the software:

1. To use the software, run ONLY the Program.py file.

2. The program's user-interface (terminal message displays) will instruct the user on the finer details of how to proceed.

3. Note: In its current state, the software is nearly only capable of receiving user-inputs in the form of integers associated with their commands. Exceptions to this include entering the "Quit" command, and entering the name (ID) for a new task when using the `add_task` function.


## Development Environment 

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python version: Python 3.10+
* Public Python libraries: firebase_admin [(Installation instructions)](https://firebase.google.com/docs/admin/setup)
* Local Python libraries: [Task](Task.py), [CloudLink](CloudLink.py)


## Useful Websites to Learn More

I found these websites useful in developing this software:

* [Firebase tutorials](https://firebase.google.com/docs/firestore/manage-data/add-data#python_22)
* [MongoDB Cloud database introduction](https://www.mongodb.com/resources/basics/databases/cloud-databases)
* [ChatGPT](https://www.google.com/aclk?sa=L&ai=DChsSEwi7-pa6rY6QAxVoNEQIHfioG60YACICCAEQABoCZHo&co=1&gclid=Cj0KCQjwrojHBhDdARIsAJdEJ_cH9CpwqWt4uFPySnfhclvBsSElIGXVDIVM-uLiUBO6JrSfeFEv77EaApB9EALw_wcB&cid=CAASNuRoHPWdke2WignPS2G9QLtRDdSPDidrkXV6zF8kdAJBW2sPLWe3hSlPyf6rGmBf16nwgZJz9Q&cce=1&sig=AOD64_1xqUP8QcDkt-pAcDNyPWor6Q_Y_w&q&adurl&ved=2ahUKEwjQko-6rY6QAxV_E0QIHf7WBz0Q0Qx6BAgLEAE)


## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Implement user-notification of changes to database through the use of a local file (json, perhaps?). In the case of a mismatch between the local and cloud databases, user will be notified upon running the main Program.
* [ ] Expand the provided functionality available to the user, such as customizing fields for new tasks, deleting or adding fields to existing tasks, etc.
* [ ] Improve reliability and robustness of program by addressing weakpoints in code that are susceptible to breaking. For example, mismanagement of user-inputs can break the program should the user make an unexpected input.
