#class ClassName:
# logic

'''class Sample:
    def greetings(self):
        print("Hello World !")
    def name(self):
        print("name")
obj = Sample()
obj.greetings()
obj.name()

class SampleVar:
    def __init__(self):
        self.var_name = "Shyam"
        self.age = 30
        print(self.var_name,self.age)
obj1= SampleVar() '''


class UserData:
    def __init__(self,name,course):
        self.name = name
        self.course = course

    def data(self):
        print("institution name is ", self.name,"Course name is ",self.course)

name = input("Enter the name: ")
course = input("Enter the course name: ")
user = UserData(name,course)
user.data()
