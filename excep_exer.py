# exception exercis 1st
def divide(a,b):
    try:
     return a/b
    except ZeroDivisionError:
       print("please don't be kept the divisor is to be zero")
    except TypeError:
       print("please enter valid no")
    except:
       print("unexpected error")
# print(divide(2,5))
# print(divide(4,0))
# print(divide(3,'e'))

