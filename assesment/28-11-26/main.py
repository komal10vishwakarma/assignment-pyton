from model.employee import Employee
from service import service
from service.service import Service
from database.connectivity import Database



while True:
    print("""
========== EMPLOYEE PAYROLL MANAGEMENT SYSTEM ==========

1-Add Employee
2-Update Employee
3-Display All Employees
4-Department-wise Employee Report
5-Salary Increment
6-Display Highest Paid Employee
7-Display Employees Above Average Salary
8-Exit
    """
          )
    try:
        choice=int(input("enter your choice here..."))
    except ValueError:
        print("Plss enter the correct value")
    if choice==1:
        emp_id=int(input("enter the id here..."))
        emp_name=input("enter the name here...")
        department =input("enter the department here...")
        salary=float(input("enter salary here...."))
        experience=int(input("enter the experience   here..."))
        employee=Employee(emp_id,emp_name,department,salary,experience)
        service.add_employee(employee)
        

    elif choice==2:
        service.update_employee()
    elif choice==3:
        service.displayallemployees()
    elif choice==4:
        department = input("enter the department here...")
        service.departmentwiseemployeereport(department)
    elif choice==5:
        service.salary_inc(employee)
    elif choice==6:
        service.get_highest_paid_employee()
    elif choice==7:
        pass
    elif choice==8:
        print("thank you for")
        break
    else:
        print("thank you for using the application")
        break