""" use a list comprehension to sqaure each off number in a list  the list is input bya squence of comma
seprated numbers.
suppose the following input is supplied to the program :
1,2,3,4,5,6,7,8,9
then , the output should be :
1,3,5,7,9"""

values = input()
numbers = [ y for y in values.split(",") if int (y)%2!=0]
print(" , ".join (numbers))
