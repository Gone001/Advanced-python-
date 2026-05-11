#store = [(name, int(age), float(salary)) for name, age, salary in [input( "Enter name age salary: ").split() for _ in range(2)]]
#print(store)

# without list compherensive 

value=int(input("Enter the no of records you want "))
data=[]
for i in range (value):
    
    name,age,salary=input("Enter the name ,age ,salary ").split()
    age=int(age)
    salary=float(salary)
    data.append((name,age,salary))
    
for name, age, salary in data:

    print(f"Name : {name}\nAge : {age}\nSalary : {salary}")