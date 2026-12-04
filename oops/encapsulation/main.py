from employee import Employee
from bank import Bank



# e=Employee()

# # print(e.__salary) //provides error as it is a private variable 

# salary=e.getSalary()

# print(salary)

# e.setSalary(60000)

# updatedSalary=e.getSalary()

# print(updatedSalary)


# # e.setSalary(45000)


bank=Bank(1000)

bank.deposit(10000)

print(bank.balance())

bank.withdraw(2500)

print(bank.balance())