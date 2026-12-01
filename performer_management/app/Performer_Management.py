def get_performer_name(name):
    return "Hello " + name + "!"

def banner():
    print("""
    -----------------------------------------
            Performer Management
        Collection of band information
    -----------------------------------------
    """)

def main():
    banner()
    get_performer_name("Slipknot")

if __name__ == "__main__":
    main()