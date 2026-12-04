from a import A


class B(A):

    def show(self):
        super()

        print(super().id)
        print(super().name)
        print(super().age)
        print(super().course)
        

