"""
my_list=["January", "February", "March"]
print(my_list[2])
my_list.append("April")
print(my_list)
print(my_list[3])
print(my_list[4])
"""
my_set={"January", "February", "March"}
for element in my_set:
    print(element)

my_set.add("April")
print(my_set)
my_set.remove("January")
print(my_set)

my_list=["January", "February", "March", "January"]
my_list.remove("January")
print(my_list)

print({1, 3, "text"})
print(type({1, 3, "text"}))
print(int("20"))

my_dictionary={"days":20, "unit":"hours", "message":"all good"}
print(my_dictionary["message"])
print(my_dictionary.get("message"))
