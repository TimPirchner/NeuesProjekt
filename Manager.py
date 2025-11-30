class Manager:
    def __init__(self, name, staff_id):
        self.name = name
        self.staff_id = staff_id
    staff_IDs = [1234]

def start():
    print("""
Hallo, was möchtest du tun?:
Neuen Nutzer hinzufügen : 1
Nutzer entfernen : 2
Nutzer suchen : 3
Nutzer auflisten : 4
Matching engine starten : 5
""")