from database.connectivity import Database
from model import employee
from model.employee import Employee
from service import service

class EmployeeDao:
    def saveemployee(self,employee):
            print("DAO: saving employee")
            db = Database()
            connection=db.get_connect()
            cursor=connection.cursor()
            query="insert into e    mployee(emp_id,emp_name,department,salary,experience) values(%s,%s,%s,%s,%s)"
            values=(employee.id,employee.name,employee.department,employee.salary,employee.experience)
            cursor.execute(query,values)
            connection.commit()
            print("emp saved successfully")

    def update_employee(self,employee):
        db =Database()
        connection=db.get_connect()
        cursor=connection.cursor()
        query="update employee set emp_name=%s,department=%s,salary=%s,experience=%s where id=%s"
        values=(employee.name,employee.department,employee.salary,employee.experience,employee.id)
        cursor.execute(query,values)
        connection.commit()
        affectedrows=cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows

    def Display_Employees(self):
        db =Database()
        connection=db.get_connect()
        cursor=connection.cursor()
        query="select emp_id,emp_name,department,salary,experience  from employee"
        r=cursor.fetchall(query)
        employees=[]
        for i in r:
            employee=Employee(i[0],i[1],i[2],i[3],i[4])
            employees.append( employee)
        cursor.close()
        connection.close()
        return employees
    
    def salary_inc(self,id):
        db =Database()
        connection=db.get_connect()
        cursor=connection.cursor()
        query="update employee set salary=%s where id=%s "
        values=(employee.salary,employee.id)
        cursor.execute(query,values)
        connection.commit()
        affectedrows=cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows

    def get_highest_paid_employee(self):
        db =Database()
        connection=db.get_connect()
        cursor=connection.cursor()
        query="select * from employee where salary=(select max(salary) from employee)"
        cursor.execute(query)
        result=cursor.fetchone()
        cursor.close()
        connection.close()
        if result:  
            return Employee(result[0],result[1],result[2],result[3],result[4])
        return None