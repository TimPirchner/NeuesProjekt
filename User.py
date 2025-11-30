class User:
    def __init__(self, name, age, goal, level = "", interessen=None, studio ="FlexXFit"):
        self.name = name
        self.user_id = 3
        self.age = age
        self.goal = goal
        self.level = level
        if interessen is None:
            self.interests = list()
        else:
            self.interests = list(interessen)
        self.studio = studio
        self.premium = False
        print(age)





    def attributes_to_str(self):
        f"""
        | Name: {self.name}
        | Alter: {self.age}
        | Ziel: {self.goal}
        | Level: {self.level}
        | Interessen: {self.interests}
        | Studio: {self.studio}
        """


    def __str__(self):
        return (f"""
==============================
| User ID: {self.user_id}    
==============================   
{self.attributes_to_str()}
==============================""")




    def update_data(self):

        print("""
Welche Daten möchtest du anpassen?:
Alter = 1
Ziel = 2
Level = 3
Interessen = 4
Studio = 5""")

        befehl = int(input(""))
        match befehl:
            case 1:
                new_age = int(input("Wie lautet dein Alter?:\n"))
                self.age = new_age
            case 2:
                new_goal = input("Wie lautet dein Ziel?:\n")
                self.goal = new_goal
            case 3:
                new_level = input("Wie lautet dein Level?:\n")
                self.level = new_level
            case 4:
                new_interests = input("Wie lauteten deine Interessen?:\n")
                def update_interests(*interests):
                    self.interests.extend(interests)
                update_interests(new_interests)

            case 5:
                new_studio = input("Wie heißt dein Studio?:\n")
                self.studio = new_studio
            case _:
                print("invalid input")


#------------------------------------------------------------------------------------------
#premium






class Premium_User(User):
    def __init__(self, name, age, goal, level = "", interests=None, studio = "FlexXFit", training_frequency = ""):
        super().__init__(name, age, goal, level, studio)
        self.training_frequency = training_frequency
        self.user_id = 1
        self.premium = True
        if interests is None:
            self.interests = list()
        else:
            self.interests = list(interests)




    def __str__(self):
        return (f"""
==============================
| pUser ID: {self.user_id}    
==============================   
{self.attributes_to_str()}  
|Training Frequency: {self.training_frequency}
==============================
""")




    def update_data(self):

        print("""
Welche Daten möchtest du anpassen?:
Alter = 1
Ziel = 2
Level = 3
Interessen = 4
Studio = 5
Training Frequency = 6
""")

        befehl = int(input(""))
        match befehl:

            case 1:
                new_age = int(input("Wie lautet dein Alter?:\n"))
                self.age = new_age

            case 2:
                new_goal = input("Wie lautet dein Ziel?:\n")
                self.goal = new_goal

            case 3:
                new_level = input("Wie lautet dein Level?:\n")
                self.level = new_level

            case 4:
                new_interests = input("Wie lauteten deine Interessen?:\n")

                def update_interests(*interests):
                    self.interests.extend(interests)
                    return self.interests
                update_interests(new_interests)

            case 5:
                new_studio = input("Wie heißt dein Studio?:\n")
                self.studio = new_studio

            case 6:
                new_training_frequency = input("Wie hoch ist deine Trainings Frequency?:\n")
                self.training_frequency = new_training_frequency

            case _:
                print("invalid input")





#-------------------------------------------------------


all_users = {}
def list_users():
    for name, user in all_users.items():
        print(f"Name : {name}")
        print(f"Age : {user.age}")
        print(f"Ziel : {user.goal}")
        print(f"Level : {user.level}")
        print(f"Studio : {user.studio}")



def start():
    print("Hey! Um dich anzumelden brauchen wir ein paar Informationen über dich!")
    name = input("Wie heißt du?:\n")
    age = input("Wie Alt bist du?:\n")
    goal = input("Wie lautet dein Ziel?:\n")
    premium = int(input("""
Möchtest du ein kostenpflichtiges Premium abo kaufen für 4,99$ im Monat?:
Premium = 1
Normal = 2
"""))
    if premium == 1:
        name = Premium_User(name, age, goal)
        all_users[name] = Premium_User
    elif premium == 2:
        name = User(name, age, goal)
        all_users[name] = User



    print("Dein Konto wurde erstellt.")
    next_step = int(input(f"""
Was möchtest du als nächstes tun?
Daten anpassen? : 1
Nutzer liken? : 2
Matchen? : 3"""))

    if next_step == 1:
        list_users()
