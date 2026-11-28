import mysql.connector
class Database:
    def __init__(self):
        self.con = mysql.connector.connect(host="localhost",port=3306,user="root",password="Komal",database="company_db1",use_pure=True)

    def get_connect(self):
        return self.con
        