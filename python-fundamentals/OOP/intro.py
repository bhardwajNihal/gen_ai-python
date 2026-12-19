
# 1. simple class definition
class animal:
    pass


# adding attributes and methods

class student:
    name = "random"
    age = 11


s1 = student()      # that's it, it creates an object from that class

print(s1.age)
print(s1.name)



# constructor
    # defined using the __init__(self) syntax
    # unlike cpp or java, here the 1st parameter "self" is required to decribe the current object context

class student_():

    def __init__(self, name, age):      # self is technically just a parameter, just passed to the constructor 1st just to represent the current object, it can be written anything as self keyword is not reserved
        self.name = name
        self.age = age


s2 = student_("ram", 22)

print(s2.name)
print(s2.age)

# can also add additional attributes to the object
s2.height = 175
s2.department = "cse"
print(s2.height)
print(s2.department)

# del an attribute
del s2.height
# print(s2.height)        # will give an error, as height no longer exists


# adding methods to the class

class car():
    def __init__(self, model, color):
        self.model = model
        self.color = color

    # method to display the specs
    def display(self):           # self is passed as context to current object   
        print(self.model)
        print(self.color)       


c1 = car("suv", "black")
c1.display()

# or 
car.display(c1)     # here passing directly passing the object as reference


#INSTANCE ATTRIBUTES v/s CLASS ATTRIBUTES

    # attribute belonging to the object is instance attribute
    # added through the constructor

    # while the attributes belonging to the class common to all the objects created using it
    # is the class attributes


class animal():
    eats = "food"

    def __init__(self, name):
        self.name = name


a1 = animal("lion")
a2 = animal("deer")

# # the name give to the class animal through constructor belongs to the object - instance attributes

# # both eats food for now, food here is a class attribute

print(animal.eats)      ## also all animal eats food
print(a1.eats)
print(a2.eats)

# food can be more specific for animals now
# just assign it to the different objects

a1.eats = "flesh"
print(animal.eats)          # class attribute remain same
print(a1.eats)          # individual object a1 now eats flesh
print(a2.eats)              # another object from the same class remains unaffected by the change in any other class


# so instance variable is different for different objects
# class variable is shared accross objects



#-------------------------------

# types of methods 
    # instance method
        # uses the self keyword for current object context
        # changes, or does object related tasks
    # class method
        # doesn't require "self" 
        # just a "@classmethod" declaration at the top
        # and a "cls" parameter in place of self
        # used to modify class attributes
    # static method
        # its doesn't require any additional parameters i.e. self or cls
        # just a declaration - "@staticmethod"


class random():
    rand = "rand"

    def __init__(self, name):
        self.name = name

    # instance method
    def displayname(self):
        print(self.name)

    def changerand(self,name):      # instance method to try to change the class attribute "rand"
        self.rand = name        # only changes for the object


    # class method for the same
    @classmethod
    def changeRandGlobally(cls, name):
        cls.rand = name


    # static method
    @staticmethod
    def add(num1, num2):
        return num1 + num2

# print(random.name)            # error : as name doesn't exist for the class

r1 = random("hello")
print(random.rand)      # printing class attribute
print(r1.rand)          # r1 object has the same rand attribute defined in the parent class
print(r1.name)      
r1.displayname()

r1.changerand("ram")    # tried to the change the class attribute via an instance method
print(r1.rand)              # rand changed locally only for the object r1
print(random.rand)      # class's rand remains unchanged

# calling class method
random.changeRandGlobally("hello world")

print("after change via class method : " + random.rand)
print(r1.rand)


# calling static method 

randResult = r1.add(1,2)
print(randResult)