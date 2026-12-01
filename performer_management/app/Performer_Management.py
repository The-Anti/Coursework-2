def get_performer_name(name):
    global List_Of_Performers
    List_Of_Performers.append(name)
    return "Hello " + name + "!"

def find_name(name):
    global List_Of_Performers
    iteration = 0
    while True:
        temp = List_Of_Performers[iteration]
        if temp == name:
            return iteration
        iteration += 1
        

def banner():
    print("""
    -----------------------------------------
            Performer Management
        Collection of band information
    -----------------------------------------
    """)

List_Of_Performers = []

def main():
    banner()
    performerName = input("Please input your performer name: ")
    
    if performerName in List_Of_Performers:
        editPermission = input("The name already exists. Do you wish to edit your name? (y/n) ")
        
        if editPermission.lower() == "y":
            newPerformerName = input("Please input your new performer name or input nothing to delete entry: ")
            
            if newPerformerName == "":
                List_Of_Performers.remove(performerName)
                
            List_Of_Performers[find_name(performerName)] == newPerformerName
            
    get_performer_name(performerName)

if __name__ == "__main__":
    main()