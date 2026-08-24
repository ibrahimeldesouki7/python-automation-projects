# calculation_to_units=24
# name_of_unit="hours"
#
# print(f"20 days are {20*calculation_to_units} {name_of_unit}")
# print(f"35 days are {35*calculation_to_units} {name_of_unit}")
# print(f"50 days are {50*calculation_to_units} {name_of_unit}")
# print(f"110 days are {110*calculation_to_units} {name_of_unit}")

calculation_to_units=24
name_of_unit="hours"

# def days_to_units(num_of_days):
#     print(f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}")
#     print("All good!")
# days_to_units(20)
# days_to_units(35)
# days_to_units(50)
# days_to_units(110)


# def days_to_units(num_of_days, custom_message):
#     print(f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}")
#     print(custom_message)
# days_to_units(20, "awesome!")
# days_to_units(35, "Looks good!")

# def scope_check(num_of_days):
#     my_var="variable inside function"
#     print(name_of_unit)
#     print(num_of_days)
#     print(my_var)
# scope_check(20)

# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"
# user_input = input("Hey user!, enter a number of days and i will convert it to hours!\n")
# user_input_number = int(user_input)
# calculated_value = days_to_units(user_input_number)
# print(calculated_value)

# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"

def days_to_units(num_of_days, conversion_unit):
    if conversion_unit == "hours":
        return f"{num_of_days} days are {num_of_days * 24} {conversion_unit}"
    elif conversion_unit == "minutes":
        return f"{num_of_days} days are {num_of_days * 24 * 60} {conversion_unit}"
    else:
        return "unsupported unit"

def validate_and_execute():
    try:
        user_input_number = int(days_to_unit_dictionary["days"])
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number, days_to_unit_dictionary["unit"])
            print(calculated_value)
        elif user_input_number == 0:
            print("You entered a zero, please enter a valid positive number")
        else:
            print("Your input is a negative number. no conversion for you!")
    except ValueError:
        print("Your input is not a valid number. Don't ruin my program!")
user_input = ""
while user_input != "exit":
    user_input = input("Hey user!, enter a number of days and i will convert it to hours!\n")
    if user_input == "exit":
        break
    days_to_unit = user_input.split(":")
    print(days_to_unit)
    days_to_unit_dictionary = {"days": days_to_unit[0], "unit": days_to_unit[1]}
    validate_and_execute()
    # for num_of_days_element in days_to_unit:
    #     validate_and_execute()

