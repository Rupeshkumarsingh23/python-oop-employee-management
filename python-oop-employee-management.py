class person:
    def __init__(self,age,name):
        self.age=age
        self.name=name
    def __str__(self):
        return f"age:{self.age},name:{self.name}"
class Emp(person):
        def __init__(self,age,name,id,salary):
            super().__init__(age,name)
            self.id=id
            self.salary=salary
        def income(self):
            return self.salary
        def __str__(self):
            return f"{super().__str__()},id:{self.id},salary:{self.salary}"
class manager(Emp):
        def __init__(self,age,name,id,salary,bonous):
            super().__init__(age,name,id,salary)
            self.bonous=bonous
        def income(self):
            return super().income()+self.bonous


        def __str__(self):
            return f"{super().__str__()},bonous:{self.bonous}"
obj=manager(23,"Rupesh kumar singh",101,80000,50000)
print(obj)
print("salary of manager is",Emp.income(obj))
print("total income of manager",obj.income())

