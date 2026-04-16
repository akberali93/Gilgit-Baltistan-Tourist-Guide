 
 #1:Menu_Places.
#2:show_places.
#3: show_details.
#4: suggest
#5: Exit
# ==============================
# Gilgit Baltistan Tourist Guide
# ==============================

places = {
    "Hunza": {
        "season": "Summer",
        "famous": ["Attabad Lake", "Mountains", "Culture"]
    },
    "Skardu": {
        "season": "Summer",
        "famous": ["Deosai Plains", "Lakes", "Cold Desert"]
    },
    "Fairy Meadows": {
        "season": "Summer",
        "famous": ["Nanga Parbat", "Camping"]
    },
    "Khunjerab Pass": {
        "season": "Winter",
        "famous": ["Snow", "China Border"]
    }
}
def menu():
    print("\n===== Tourist Guide GB =====")
    print("1. Show All Places")
    print("2. Show Place Details")
    print("3. Suggest Place by Season")
    print("4. Exit")

def show_places():
    print("\nTourist Places:")
    for place in places:  
        print("-", place)

def show_details():
    name = input("Enter place name: ")
    
    if name in places:  
        print("\nDetails of", name)
        print("Best Season:", places[name]["season"])
        print("Famous For:")
        
        for item in places[name]["famous"]: 
            print("  -", item)
    else:
        print(" Place not found!")

def suggest():
    season = input("Enter season (Summer/Winter): ")
    
    print("\nSuggested Places:")
    
    for place, info in places.items():  
        
    
        if season == "Summer":
            if info["season"] == "Summer":
                print("-", place)
                
        elif season == "Winter":
            if info["season"] == "Winter":
                print("-", place)
                
        else:
            print(" Invalid season!")
            break

while True:
    menu()
    choice = input("Enter your choice: ")
    
    if choice == "1":
        show_places()
        
    elif choice == "2":
        show_details()
        
    elif choice == "3":
        suggest()
        
    elif choice == "4":
        print("Thank you for using Tourist Guide ")
        break
        
    else:
        print(" Invalid choice, try again!")
main()