class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = int(salary)

    def show(self):
        print(f"Name:{self.name} \n Salary :{self.salary}\n")

data=int(input("HOW many employee data you want to seed:"))
employees = [Employee(*input("Enter name salary: ").split()) for _ in range(data)]

for emp in employees:
    emp.show()