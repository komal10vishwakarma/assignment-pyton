

from datetime import date
class Found:
    def __init__(self,item_name,description,contact,location):
        self.item_id = None
        self.item_name=item_name
        self.description=description
        self.location=location
        self.item_date = date.today()
        self.contact =contact 
       