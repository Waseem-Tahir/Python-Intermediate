# error raise example 2

# class Mobile:
#     def __init__(self,name):
#         self.name=name
# class New_Mobile(self):
#     self.new=[]
#     self.mob=mob

#     if ( mob isinstance(mob,Mobile)):
#         new.append(mob)
#     else(
#         raise ValueError("the new mobile is not inherit with parent class")
#     )
# obj=Mobile('Samsung 18 pro')
# obj2="Infinix 10"
# p=(obj2)



class Mobile:
    def __init__(self,name):
        self.name=name
class My_mobile:
    def __init__(self):
        self.mobiles=[]
    def add_mobiles(self,newmobile):
        if isinstance(newmobile,Mobile):
         self.mobiles.append(newmobile)
        else:
          raise  TypeError ( 'new mobile should be instance of Mobile')

obj1=Mobile('Samsung 18 pro')
mobile='Spark 7'
obj2=My_mobile()
# obj2.add_mobiles(mobile)
obj2.add_mobiles(obj1)
last_result=obj2.mobiles
print(last_result[0].name)
# print(obj2.mobiles)

