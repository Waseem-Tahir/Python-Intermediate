# multile_inheritance

class A:
    def afun(self):
        return 'Hi i am in a class'
    def hellow(self):
        return "hellow from a class"
class B:
    def bfun(self):
        return 'Hi i am in b class'
    def hellow(self):
        return "hellow from b class"
class C:
    def cfun(self):
        return 'Hi i am in c class'
    # def hellow(self):
        # return "Helow from c class"
class D(A,B,C):
    pass
instance=D()
# print(instance.hellow())

# print(help(D))          # |
# print(D.__mro__)        # |----> both three have same function()
# print(C.mro())          # |