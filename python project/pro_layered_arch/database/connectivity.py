import mysql.connector as a

def get_connection():
    con=a.connect(
        host='localhost',
        port=3306,
        user='root',
        database='lost_and_found',
        password='komal',
        use_pure=True
        
    )
    return con 