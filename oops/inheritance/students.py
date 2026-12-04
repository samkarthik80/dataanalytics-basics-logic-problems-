class Students:

    name=""
    age=0

    def __init__(self,name,age):
        print("hello from constructor")
        self.name=name
        self.age=age


    def display(self):
        print("hello from display function in class Students")
        print(self.name)
        print(self.age)


    

