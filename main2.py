# from helper import validate_and_execute, user_input_message
#
# user_input=""
# while user_input != "exit":
#     user_input=input(user_input_message)
#     days_and_unit=user_input.split(":")
#     print(days_and_unit)
#
#     days_and_unit_dictionary={"days": days_and_unit[0], "unit": days_and_unit[1]}
#     validate_and_execute(days_and_unit_dictionary)
# """  for num_of_days_element in set_of_days:
#         validate_and_execute() """


# from helper import validate_and_execute, user_input_message
#
# user_input = ""
# while user_input != "exit":
#     user_input=input(user_input_message)
#     if user_input == "exit":
#         break
#     days_to_unit = user_input.split(":")
#     print(days_to_unit)
#     days_and_unit_dictionary = {"days": days_to_unit[0], "unit": days_to_unit[1]}
#     validate_and_execute(days_and_unit_dictionary)


from datetime import datetime

user_input=input("enter your goal with a deadline separated by a colon\n")
input_list=user_input.split(":")
goal=input_list[0]
deadline=input_list[1]
deadline_date=datetime.strptime(deadline, "%d.%m.%Y")
today_date = datetime.today()
time_till = deadline_date - today_date
hours_till = int(time_till.total_seconds()/60/60)
print(f"Dear USer! Time remaining for your goal: {goal} is {hours_till} hours")

# print(datetime.strptime(deadline, "%d.%m.%Y"))
# print(type(datetime.strptime(deadline, "%d.%m.%Y")))
# print(datetime.today())












