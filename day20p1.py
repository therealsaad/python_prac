price =34
item_name = "system"
txt = "the price of a {} is {} dollars"
print(txt.format(item_name,price))
 ## another example of an string formating
import math
qty = 234
item_no =324
price=32
gst=5.76 
myorder = "i want {} pieces of  item number {} for {:.2f} , incl {} dollar."
print(myorder.format(qty,item_no,price,gst+price))


##another
myorder = "I have a {carname}, it is a {model}."
print(myorder.format(carname = "Ford", model = "Mustang"))
