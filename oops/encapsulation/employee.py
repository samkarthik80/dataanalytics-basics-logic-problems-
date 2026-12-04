class Employee:

    # constructor
    def __init__(self):
        self.__salary=0


    # getter function used to read the private variable
    def getSalary(self):
        return self.__salary


    # setter method to set the new value
    def setSalary(self,salary):
        # print(salary)
        self.__salary=salary