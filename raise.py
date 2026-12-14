# raise error # in this method you want to change the error type and keep your own generated error.

def add(a,d):
 if (type(a) and type(d) is int):
  return(a+d)
 else:
  raise ValueError("OOps you type wrong data type.")
print(add(2,3))
# print(add('e','f'))