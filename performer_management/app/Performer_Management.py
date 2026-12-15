import csv

Performers = {}

def get_saved_performers_as_dict():
    performers = {"performer name": "contact details"}

    with open("app/Performer_Records.csv") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            performers[row[0]] = row[1]
    return performers

def add_performers_into_csv(performer_details):
    # Source - https://stackoverflow.com/a/21870021
    # Posted by Óscar López
    # Retrieved 2026-12-15, License - CC BY-SA 3.0
    
    if performer_details == {}:
        return

    performer, contacts = zip(*performer_details.items())

    with open("app/Performer_Records.csv", "a", newline="") as file:
        writer = csv.writer(file)
        for i in range(len(performer)):
            writer.writerow([performer[i]] + [contacts[i]])
            
def add_band(name, contacts):
    global Performers
    Performers[name] = contacts
    add_performers_into_csv(Performers) 
    return Performers

def remove_band(name):
    global Performers
    Performers = get_saved_performers_as_dict()
    del Performers[name]
    
    performer, contacts = zip(*Performers.items())

    with open("app/Performer_Records.csv", "w", newline="") as file:
        writer = csv.writer(file)
        for i in range(len(Performers)):
            if i == 0:
                writer.writerow(["performer name"] + ["contact details"])
            else:
                writer.writerow([performer[i]] + [contacts[i]])
                
    Performers = {}
    

def banner():
    print("""
    -----------------------------------------
            Performer Management
        Collection of band information
    -----------------------------------------
    
    To add your band: 1
    To edit an existing band: 2
    To delete your band: 3
    To view all bands: 4
    
    Type 'Exit' to exit out
    """)




def main():
    get_saved_performers_as_dict()
    option = ""
    banner()
    while option.lower() != "exit":
        option = input("Please select one of the four options (1, 2, 3, 4 or exit): ")
     
        if option == "1":
            band_name = input("Please enter your band name: ")
            band_contacts = input("Please enter your contact details: ")
            add_band(band_name.lower(), band_contacts)
            
        if option == "2" or option == "3":
            band_name = input("Please enter your band name: ")
            
            try:
                remove_band(band_name)
            except KeyError:
                print("Band name not found. Please try again.")
                continue
            
            if option == "2":
                new_band_name = input("Please enter your new band name: ")
                new_band_contacts = input("Please enter your contact details: ")
                add_band(new_band_name.lower(), new_band_contacts)
            
        if option == "4":
            print(get_saved_performers_as_dict())
            print(Performers)
            

if __name__ == "__main__":
    main()