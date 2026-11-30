from model.lost_item import Lost
from model.found_item import Found
from service.service import Service
service=Service()
while True:
    print("""
1. Report Lost Item
2. Report Found Item
3. View Lost Items
4. View Found Items
5. Search Lost Item
6. Search Found Item
7. Exit
    """)
    try:
        choice=int(input("Enter Your Choice Here-----"))
    except ValueError:
        print("Enter Choice Correctly...")
        continue
    if choice==1:
        item_name=input("Enter The Lost item Name Here....")
        description=input("Enter The Description Of The Lost Item...")
        location=input("Enter The Location Where You Find The Item...")
        contact=(input("Enter Your Contact Number Here..."))
        lost=Lost(item_name,description,location,contact)
        service.addlostitem(lost)
        
 
    elif choice==2:
        item_name=input("Enter The Found item Name Here....")
        description=input("Enter The Description Of The Lost Item...")
        location=input("Enter The Location Where You Find The Item...")
        contact=(input("Enter Your Contact Number Here..."))
        found=Found(item_name,description,location,contact)
        service.addfounditem(found)

    elif choice==3:
        service.displaylostitem()

    elif choice==4:
        service.displayfounditem()

    elif choice==5:
        try:
            item_name=(input("Enter The Lost Item Name..."))
        except ValueError: 
             print("Please Enter Valid Name...")
             continue
        service.searchlostitem(item_name)
        
    elif choice==6:
        try:
            item_name=(input("Enter The Found Item Name.."))
        except ValueError:
            print("Please Enter Valid Id...")
            continue
        service.searchfounditem(item_name)

    
    elif choice==7:
        print("Thank You For Using Lost & Found")
        break

    
    else:
        print("Invalid Choice")