import User
import Manager

#Begrüßung
log_in = int(input("""
Einloggen als
Verwalter : 1
Nutzer : 2
"""))
if log_in == 1:
    id_validation = int(input("Wie lautet deine staff ID?:\n"))
    if id_validation in Manager.Manager.staff_IDs:
        Manager.start()
    else:
        print("You are not a Manager!")

if log_in == 2:
    User.start()