import bcrypt

class User:
    def __init__(self, id, name, surname, login, password_hash, access_token):
        self.id = id
        self.name = name
        self.surname = surname
        self.login = login
        self.password_hash = password_hash
        self.access_token = access_token

users = []

def hashPassword(password, rounds):
    password = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=rounds)
    hashed = bcrypt.hashpw(password, salt)
    return hashed
  

def register(name, surname, login, password):
    hashed = hashPassword(password, 12)
    user = User(len(users)+1, name, surname, login, hashed, False)
    users.append(user)
    return user



def login(login, password):
    for user in users:
        if user.login == login:
            if bcrypt.checkpw(password.encode("utf-8"), user.password_hash):
                print("Loged in")
                user.access_token = True
                return user     
            else:
                print("invalid login or password")  
        else: 
            print("invalid login or password")
    print("User nt found")
    return None
          

def logout(login):
    for user in users:
        if user.login == login:
            if user.access_token == True:
                user.access_token = False
                print("Loged out")
                return None
    return None


register("Bob", "Bobowich", "superLoinBobowich", "Secretpassword")
print(users)
login("superLoinBobowich", "Secretpassword")
logout("superLoinBobowich")