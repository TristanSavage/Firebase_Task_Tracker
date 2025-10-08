### NOTE: This is a sandbox program only

# import firebase_admin
# from firebase_admin import credentials, firestore
# import datetime
# import json



# cred = credentials.Certificate("To-Do_List.json")
# firebase_admin.initialize_app(cred)
# db = firestore.client()




# class Task:

#     def __init__(self, name, duration=60, priority=5) -> None:
#         self.name = name
#         self.duration = duration
#         self.priority = priority

#     def from_dict(source):
#         pass

#     def to_dict(self):
#         return dict(name = self.name,
#                     duration = self.duration,
#                     priority = self.priority)

#     def __repr__(self) -> str:
#         return "Task(\
#                 name={self.name},\
#                 duration={self.duration},\
#                 priority={self.priority}\
#             )"

# task_name = input("Enter task name: ")
# task_duration = int(input("Enter task duration in minutes: "))
# task_priority = int(input("Enter task priority (between 1 - 10): "))

# newTask = task(name=task_name, duration=task_duration, priority=task_priority)
# test_dict = newTask.to_dict()

# for k,v in test_dict.items():
#     print(f"{k} : {v}")

# dict_to_json_str = json.dumps(test_dict)
# print(dict_to_json_str)

# # with open("Backup.json", "w", encoding="utf-8") as f:
# #     json.dump(test_dict, f)

# with open("Backup.json", "r", encoding="utf-8") as f:
#     loaded = json.load(f)
# print(loaded)
# print(loaded["name"])



# json_to_dict = json.loads(dict_to_json_str)
# print(json_to_dict["name"])



# data = {
#     "stringExample": "Hello, World!",
#     "booleanExample": True,
#     "numberExample": 3.14159265,
#     "dateExample": datetime.datetime.now(tz=datetime.timezone.utc),
#     "arrayExample": [5, True, "hello"],
#     "nullExample": None,
#     "objectExample": {"a": 5, "b": True},
# }

# db.collection("data").document("one").set(data)


# # # result = db.collection("Tasks").get()
# # # for record in result:
# # #     data = record.to_dict()
# # #     print(f'{record.id} : Priority {data["Priority"]}')

# # # choice = input("Select an Assignment: ")
# # # result = db.collection("Tasks").document(choice).get()
# # # data = result.to_dict()
# # # if data is None:
# # #     print("Invalid class")
# # # else:
# # #     print("Expected time demand:", data["Expected time demand"])
# # #     new_priority = int(input("What is the new priority value? "))
# # #     db.collection("Tasks").document(choice).set({"Expected time demand" : data["Expected time demand"], "Priority" : new_priority})


# # db.collection("Tasks").document("Senior Thesis").set({"Expected time demand" : 240, "Priority" : 4})

# db.collection("Tasks").document("Test task").delete()

