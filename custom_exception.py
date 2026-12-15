# custom exception
class NameTypeError(ValueError):
  pass
def validate(name):
  if len(name)<5:
    raise NameTypeError('name is too short')

username=input("enter your name : ")
validate(username)
print(f"your enter name is {username}")
