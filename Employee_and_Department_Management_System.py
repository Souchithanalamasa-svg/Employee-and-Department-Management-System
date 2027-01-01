class Employee:
    def __init__(self,ID,name,department,salary):     
        self.ID=ID
        self.name=name
        self.department=department
        self.set_salary(salary)

    def display(self):           # Display employee details
        print("ID:",self.ID)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary:",self.__salary)



    def update_info(self,new_ID,new_name,new_department,new_salary):        # Update employee information
        self.ID=new_ID
        self.name=new_name
        self.department=new_department
        self.set_salary(new_salary)
   
    def get_salary(self):   #Getter
        return self.__salary


    def set_salary(self,new_salary):  #Setter
        if new_salary>=0:
            self.__salary=new_salary
            print("Salary Updated Successfully")
        else:
            print("Salary cannot be negative")

    #Calculating annual salary
    def annual_salary(self):
        print("Annual Salary:",self.get_salary()*12)


              # Creating an object
    def display_department(self):  
        print("Department:",self.department)

print("\nBefore updating")        
emp1=Employee(101,"Souchi","IT",120000)

emp1.display()

print("\nAfter Updating")            
emp1.update_info(102,"Hema","Sales",13400)
emp1.display()

print("\nAnnual Salary")         
emp1.annual_salary()
 
print("\nDepartment")             
emp1.display_department()


#Child class
class Developer(Employee):
    def __init__(self,ID,name,department,salary,programming_language,project_name):
        super().__init__(ID,name,department,salary)

        self.programming_language=programming_language
        self.project_name=project_name

    def display(self):
        super().display()
        print("Programming Language:",self.programming_language)
        print("Project Name:",self.project_name)

#Object creation
d1=Developer(1001,"Hari","Core IT",12345,"C++","data_access")


#child class

class Tester(Employee):
    def __init__(self,ID,name,department,salary,testing_tool,testing_type):
        super().__init__(ID,name,department,salary)
        self.testing_tool=testing_tool
        self.testing_type=testing_type
    def display(self):
       super().display()
       print("Testing Tool:",self.testing_tool)
       print("Testing Type:",self.testing_type)
    
t1=Tester(1002,"Shyam","IT",157333,"Application","Software")




#Child class


class Manager(Employee):
    def __init__(self,ID,name,department,salary,team_size,project_name):
        super().__init__(ID,name,department,salary)
        self.team_size=team_size
        self.project_name=project_name
    def display(self):
        super().display()
        print("Team Size:",self.team_size)
        print("Project Name:",self.project_name)

m1=Manager(1003,"Suresh","Management",50000,8,"Python Project")

employees = [d1,t1,m1]

for emp in employees:
    print("\nEmployee Details")
    emp.display()

    print("Updating Salary")
    emp.set_salary(25000)
    print("Updated Salary:",emp.get_salary())

    print("Annual Salary")
    emp.annual_salary()



