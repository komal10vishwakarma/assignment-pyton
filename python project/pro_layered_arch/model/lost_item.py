
from datetime import date
class Lost:
    def __init__(self,item_name,description,location,contact):
        self.item_id = None
        self.item_name=item_name
        self.description=description
        self.location=location
        self.item_date = date.today()
        self.contact=contact
        