#super
'''The super function is used to call the parent(base) class inside a child(derived) class it helps in method overriding constructor chaining and avoids directly using the parent class name.'''
'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child constructor")
obj1=child("pooja",20)
print(obj1.name)
print(obj1.age)'''

'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):
    def __init__(self,name,age):
        #super().__init__(name)
        self.age=age
        print("child constructor")
obj1=child("pooja",20)
print(obj1.name)#error child has no variable name
print(obj1.age)'''

