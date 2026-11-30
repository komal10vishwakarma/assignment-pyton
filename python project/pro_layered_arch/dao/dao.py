from model.found_item import Found
from model.lost_item import Lost
from database.connectivity import get_connection


class Dao:
    def report_lost_item(self,lost):
        con = get_connection()
        
        if con is None:
            print("Database connection failed!")
            return
        cur = con.cursor()
        query="insert into lost_items(item_name,description,location,contact,item_date) values(%s,%s,%s,%s,%s)"
        values=(lost.item_name,lost.description,lost.location,lost.contact,lost.item_date)
        cur.execute(query,values)
        con.commit()
        cur.close()
        con.close()
        print("Lost Item Insert Successfully")

    def report_found_item(self,found):
        db=get_connection()
        con=db.connect()
        cur=con.cursor()
        query="insert into found_items(item_name,description,location,contact,item_date) values(%s,%s,%s,%s,%s)"
        values=(found.item_name,found.description,found.location,found.contact,found.item_date)
        cur.execute(query,values)
        con.commit()
        cur.close()
        con.close()
        print("Found Item Insert Successfully")

    def view_lost_items(self):
        con=get_connection()
        cur=con.cursor()
        query="select item_id,item_name,description,location,item_date ,contact from lost_items"
        cur.execute(query)
        rows = cur.fetchall()
        items = []
        for row in rows:
            lost = Lost(
                row[1],
                row[2],
                row[3],
                row[5]
            )
            lost.item_id = row[0]
            lost.item_date = row[4]

            items.append(lost)
        cur.close()
        con.close()
        return items


    def view_found_items(self):
        db=get_connection()
        con=db.connect()
        cur=con.cursor()
        query="select item_id,item_name,description,location,date ,contact from found_items"
        cur.execute(query)
        r=cur.fetchall()
        items = []
        for row in rows:
            lost = Lost(
                row[1],
                row[2],
                row[3],
                row[5]
            )
            lost.item_id = row[0]
            lost.item_date = row[4]

            items.append(lost)
        cur.close()
        con.close()
        return items
    
    def SearchLostItem(self,item_id):
            con=get_connection()
            cur=con.cursor()
            query="select item_name , description,location,item_date,contact from lost_items where item_id=%s"
            cur.execute(query,(item_id,))
            row = cur.fetchone()
            cur.close()
            con.close()
            if row is None:
                return None
            lost = Lost(row[1], row[2], row[3], row[5])
            lost.item_id = row[0]
            lost.item_date = row[4]
    
            return lost

    def SearchFoundItem(self,item_id):
        con=get_connection()
        cur=con.cursor()
        query="select item_name , description,location,item_date,contact from found_items where item_id=%s"
        cur.execute(query,(id,))
        row = cur.fetchone()

        cur.close()
        con.close()

        if row is None:
            return None

        found = Found(row[1], row[2], row[3], row[5])
        found.item_id = row[0]
        found.item_date = row[4]

        return found
    
    

        
