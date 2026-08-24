"""print("200 is a great number")
print(20*24*60)
print("20 days are "+str(50)+" minutes")
print(f"20 days are {50} minutes")"""

"""calculation_to_units=24
name_of_unit="hours"

print(f"20 days are {20*calculation_to_units} {name_of_unit}")
print(f"35 days are {35*calculation_to_units} {name_of_unit}")
print(f"50 days are {50*calculation_to_units} {name_of_unit}")
print(f"110 days are {110*calculation_to_units} {name_of_unit}")"""

"""
calculation_to_hours=24
name_of_unit="hours"

def days_to_units(num_of_days, custom_message):
    print(f"{num_of_days} days are {num_of_days * calculation_to_hours} {name_of_unit}")
    print(custom_message)
days_to_units(20, "awesome!")
days_to_units(35, "Looks good!")

def scope_check(num_of_days):
    my_var="variable inside function"
    print(name_of_unit)
    print(num_of_days)
    print(my_var)
scope_check(20)

"""

"""
calculation_to_units=24
name_of_unit="hours"

def days_to_units(num_of_days):
    return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"
user_input=input("Hey user, enter a number of days and i will convert it to hours!\n")
user_input_numbers=int(user_input)
calculated_value=days_to_units(user_input_numbers)
print(calculated_value)
"""
"""
calculation_to_units=24
name_of_unit="hours"

def days_to_units(num_of_days):
    condition_check=num_of_days > 0
    print(type(condition_check))
    return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"

def validate_and_execute():
    if user_input.isdigit():
        user_input_number=int(user_input)
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number)
            print(calculated_value)
        elif user_input_number == 0:
            print("you entered a 0, please enter a valid positive number")
    else:
        print("your input is not a valid number. Don't ruin my program!")

user_input=input("Hey user, enter a number of days and i will convert it to hours!\n")
validate_and_execute()
"""

"""
calculation_to_units=24
name_of_unit="hours"

def days_to_units(num_of_days):
    return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"

def validate_and_execute():
    try:
        user_input_number=int(num_of_days_element)
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number)
            print(calculated_value)
        elif user_input_number == 0:
            print("you entered a 0, please enter a valid positive number")
        else:
            print("You entered a negative number, no conversion for you!")
    except ValueError:
        print("your input is not a valid number. Don't ruin my program!")

user_input=""
while user_input != "exit":
    user_input=input("\nHey user, enter a number of days and i will convert it to hours!\n")
    #list_of_days=user_input.split(",")
    #set_of_days=set(list_of_days)

    days_and_unit=user_input.split(":")
    print(days_and_unit)

    days_and_unit_dictionary={"days": days_and_unit[0], "unit": days_and_unit[1]}
    print(days_and_unit_dictionary)

    for num_of_days_element in set_of_days:
        validate_and_execute() """



# def days_to_units(num_of_days, conversion_unit):
#     if conversion_unit == "hours":
#         return f"{num_of_days} days are {num_of_days * 24} hours"
#     elif conversion_unit == "minutes":
#         return f"{num_of_days} days are {num_of_days * 24 * 60} minutes"
#     else:
#         return f"unsupported unit"
#
# def validate_and_execute():
#     try:
#         user_input_number=int(days_and_unit_dictionary["days"])
#         if user_input_number > 0:
#             calculated_value = days_to_units(user_input_number, days_and_unit_dictionary["unit"])
#             print(calculated_value)
#         elif user_input_number == 0:
#             print("you entered a 0, please enter a valid positive number")
#         else:
#             print("You entered a negative number, no conversion for you!")
#     except ValueError:
#         print("your input is not a valid number. Don't ruin my program!")
#
# user_input=""
# while user_input != "exit":
#     user_input=input("\nHey user, enter a number of days and conversion unit\n")
#     #list_of_days=user_input.split(",")
#     #set_of_days=set(list_of_days)
#
#     days_and_unit=user_input.split(":")
#     print(days_and_unit)
#
#     days_and_unit_dictionary={"days": days_and_unit[0], "unit": days_and_unit[1]}
#     print(days_and_unit_dictionary)
#     print(type(days_and_unit_dictionary))
#     validate_and_execute()
"""  for num_of_days_element in set_of_days:
        validate_and_execute() """
















