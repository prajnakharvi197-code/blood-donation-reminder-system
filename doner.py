import hashlib, json, os
from datetime import date, timedelta

FILE = "donors.json"   
GAP = 120              


def load():
    if os.path.exists(FILE):
        return json.load(open(FILE))
    else:
        return {}

def save(users):
    json.dump(users, open(FILE, "w"), indent=2)

def hide(password):    
    return hashlib.sha256(password.encode()).hexdigest()


def register(users):
    name = input("Username: ")
    if name in users:
        return print("Name already taken")
    users[name] = {"password": hide(input("Password: ")),
                   "phone": input("Phone: "),
                   "next_date": None, "reminded": False}
    save(users)
    print("Registered!")

def login(users):
    name = input("Username: ")
    if name in users and users[name]["password"] == hide(input("Password: ")):
        return name
    print("Wrong username or password")


def donate(users, name):
    users[name]["next_date"] = str(date.today() + timedelta(days=GAP))
    users[name]["reminded"] = False   
    save(users)
    print("Thank you! Next donation date:", users[name]["next_date"])


def send_reminders(users):            
    for name, u in users.items():
        if u["next_date"] and u["next_date"] <= str(date.today()) and not u["reminded"]:
            print(f"SMS to {u['phone']}: Hi {name}, you can donate blood again!")
            u["reminded"] = True       
    save(users)


users = load()
send_reminders(users)                 
while True:
    choice = input("\n1 Register  2 Login  3 Exit: ")
    if choice == "1":
        register(users)
    elif choice == "2":
        name = login(users)
        if name and input("Press 1 to record a donation today: ") == "1":
            donate(users, name)
    else:
        break
