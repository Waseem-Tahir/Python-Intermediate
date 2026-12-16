# python debugger
# pdb in this module we learn how to find error in our program
import pdb
pdb.set_trace()
a=input("enter your present age : ")

b=5

def new_5_year_age(a,b):
    c=a+int(b)
    return (f"you will be {c} year after 5 year")
print(new_5_year_age(a,b))   # type l when you find on which line the the excution pointer is reached.

# type q to quit and type c to run formally.