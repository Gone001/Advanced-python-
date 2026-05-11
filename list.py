#list with objects 
#Here list is storing the  multiple object refrence of employee class
#employee() this line can create an object but because no variable is holding the reference of this class python memory management consider it as a garbage  
class employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=int(age)
        self.salary=float(salary)
        
        
            
data=int(input("How many records you wnat to put :"))
emp=[employee(*input("Enter the name,age,salary").split()) for i in range(data)]

for i in emp:
    print(f"Name : {i.name}\nAge : {i.age}\nSalary : {i.salary}")