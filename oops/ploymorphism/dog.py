from animal import Animal


class Dog(Animal):

    def sound(self):
        print("dog barks")
        super().sound() 