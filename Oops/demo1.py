class SupportEngineer1:
    def __init__(self , name , emp_id , branch):
        self.name = name 
        self.emp_id = emp_id
        self.branch = branch

    def employee_details(self):
        print(self.name)
        print(self.emp_id)
        print(self.branch)

emp1=SupportEngineer1("sandeep",1,"CSE")
emp2=SupportEngineer1("Sandy",2,"CSE")
emp3=SupportEngineer1("Rahul",3,"CSE")

emp1.employee_details()
emp2.employee_details()
emp3.employee_details()