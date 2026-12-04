class Bank:

    def __init__(self,amount):
        self.__amount=amount


    def deposit(self,amount):
        self.__amount+=amount

    def withdraw(self,amount):

        if amount<=self.__amount:

            self.__amount=self.__amount-amount

            return self.__amount


    def balance(self):
        return self.__amount