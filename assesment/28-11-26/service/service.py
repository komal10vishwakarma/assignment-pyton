
from model.employee import Employee
from dao.dao import EmployeeDao
from database.connectivity import Database



class service:
    def addemployee(self,employee):
        if employee.id<=0:
            print("employee id must be positive")
            return 
        if employee.name.strip()=="":
            print("name cant be empty")
            return 
        print("service: processing employee")
        dao = Employee()
        dao.saveemployee(employee)
        
    def update_employee(self,employee):
        dao = Employee()
        affectedrows=dao.update_employee(employee)
        if affectedrows==0:
            print("no employee found with this id")
        else:
            print("employee updated successfully")
    def displayallemployees(self):
        dao = Employee()
        employees = dao.getallemployees()
        if not employees:
            print("no employee found")
            return 
        for employee in employees:
            print("ID is:",employee.emp_id)
            print("Name is",employee.emp_name)
            print("Department :",employee.department)
            print("salary :",employee.salary)
            print("experience:",employee.experience)
    def salary_inc(self,employee):
        dao = Employee()
        affectedrows=dao.salary_inc(employee)
        if affectedrows==0:
            print("no employee found with this id")
        else:
            print("employee salary updated successfully")
    def departmentwiseemployeereport(self,department):
        dao = Employee()
        employees = dao.get_employees_by_department(department)
        if not employees:
            print("no employee found in this department")
            return 
        for employee in employees:
            print("ID is:",employee.emp_id)
            print("Name is",employee.emp_name)
            print("Department :",employee.department)   
            print("salary :",employee.salary)
            print("experience:",employee.experience)
