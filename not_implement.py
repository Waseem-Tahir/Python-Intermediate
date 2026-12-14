# not_implemented_error 
# raise error

# not_implemented_error raise for those situations when you called the function in a class 
#      to object and that function is differ for all subclasses so you not include that 
#          function in your class so you want to send a message on a place of an error you 
#             used the raise NotImplementedError so the coder include that specific function in the
#                 required classes.

class Animal:
    def __init__(self,name):
     self.name=name
    def sound(self):
        raise NotImplementedError ('you have to define this function into subclass')
class Cat(Animal):
   def __init__(self):
      super().__init__(self)

   def sound(self):
      return "meow meow"
class Dog(Animal):
   def __init__(self):
      super().__init__(self)
   def sound(self):
      return "bhow bhow"
obj1=Animal('animal')
obj2=Cat()
obj3=Dog()
print(obj2.sound())
print(obj3.sound())
      
      
    