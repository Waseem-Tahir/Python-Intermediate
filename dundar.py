# # dunder method.
# # polymorphism.

# class Bikes_store:
#     def __init__(self,name,model,price):
#         self.name=name
#         self.model=model
#         self.price=price
#     def bikes_full_name(self):
#         # self.cost=cost
#         # self.reliblity=reliblity
#         return (f'{self.name} {self.model} ')
#     def __str__(self):  # dundar method helps us to make print the values in a class if called by only object.
#         return f'{self.name} {self.model} {self.price}' # --> for users
#     def __repr__(self):
#        return f'\'{self.name}\', \'{self.model}\', {self.price}'
#     # def __repr__(self):
#         # return f'({self.name}, {self.model}, {self.price})'
#     def __len__(self):
#         return len(self.bikes_full_name())
#     def __sub__(self, other):          # fig 1.1   # figure 1.1 is the example of operator overloading.
#         return self.price-other.price     

# b1=Bikes_store('Honda_125','11',2300)
# # print(len(b1))
# # print(b1)
# # print(b1.__repr__())     # the special char writen by double __  is called dundar method.
# b2=Bikes_store('70_honda','13',10000)
# b3=Bikes_store('70_honda','13',18000)
# print(b2-b3)        # fig 1.1

# polymorphism
class Cars:
    def __init__(self,car_name1,car_model1,car_price1):
        self.car=car_name1
        self.car_model=car_model1
        self.car_price=car_price1
    def full_name(self):
        return f"{self.car},{self.car_model},{self.car_price}"
    def _car(self):
        return f"{self.car},{self.car_model}"
    def __len__(self):
        return (len(self.full_name()))
class My_car(Cars):
    def __init__(self,car_name1,car_model1,car_price1,engine_no,engine_cc):
        super().__init__(car_name1,car_model1,car_price1)
        self.engine_no=engine_no
        self.engine_cc=engine_cc
    def full_name(self):
        return f"{self.car},{self.car_model},{self.car_price},{self.engine_no}"
    def __len__(self):
        return 58
c1=Cars('toyota','1992',120000)
c2=My_car('sezuki','1999',140000,'12X22',30)
print(c2.full_name())
print(c1.full_name())
print(len(c1))
print(len(c2))


    
