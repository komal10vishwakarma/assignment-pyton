
from dao.dao import Dao


class Service:

    def __init__(self):
        self.dao = Dao()

    def addlostitem(self, lost):

        if (not lost.item_name.strip()
            or not lost.description.strip()
            or not lost.location.strip()
            or not lost.contact.strip()):

            print("Fields cannot be empty")
            return

        self.dao.report_lost_item(lost)
        print("Lost Item Reported Successfully!")

    def addfounditem(self, found):

        if (not found.item_name.strip()
            or not found.description.strip()
            or not found.location.strip()
            or not found.contact.strip()):

            print("Fields cannot be empty")
            return
        dao=Dao()
        dao.report_found_item(found)
        print("Found Item Reported Successfully!")

    def displaylostitem(self):

        items = self.dao.view_lost_items()

        if not items:
            print("No Lost Items Found")
            return

        for lost in items:
            print("\nItem ID:", lost.item_id)
            print("Item Name:", lost.item_name)
            print("Description:", lost.description)
            print("Location:", lost.location)
            print("Date:", lost.item_date)
            print("Contact:", lost.contact)

    def displayfounditem(self):

        items = self.dao.view_found_items()

        if not items:
            print("No Found Items Found")
            return

        for found in items:
            print("\nItem ID:", found.item_id)
            print("Item Name:", found.item_name)
            print("Description:", found.description)
            print("Location:", found.location)
            print("Date:", found.item_date)
            print("Contact:", found.contact)

    def searchlostitem(self, item_name):

        lost = self.dao.SearchLostItem(item_name)

        if lost is None:
            print("No Lost Item Found With This Name")
            return

        print("\nItem ID:", lost.item_id)
        print("Item Name:", lost.item_name)
        print("Description:", lost.description)
        print("Location:", lost.location)
        print("Date:", lost.item_date)
        print("Contact:", lost.contact)

    def searchfounditem(self, item_name):

        found = self.dao.SearchFoundItem(item_name)

        if found is None:
            print("No Found Item Found With This Name")
            return

        print("\nItem ID:", found.item_id)
        print("Item Name:", found.item_name)
        print("Description:", found.description)
        print("Location:", found.location)
        print("Date:", found.item_date)
        print("Contact:", found.contact)
