from helper import validate_and_execute, user_input_message

user_input=""
while user_input != "exit":
    user_input=input(user_input_message)
    #list_of_days=user_input.split(",")
    #set_of_days=set(list_of_days)

    days_and_unit=user_input.split(":")
    print(days_and_unit)

    days_and_unit_dictionary={"days": days_and_unit[0], "unit": days_and_unit[1]}
    print(days_and_unit_dictionary)
    print(type(days_and_unit_dictionary))
    validate_and_execute(days_and_unit_dictionary)
"""  for num_of_days_element in set_of_days:
        validate_and_execute() """















