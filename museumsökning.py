
import readchar 
import json


class Museumföremål:
    def __init__(self, namn, id, beskrivning, kontext, antal_sökningar=0, lånade_objekt=""):
   
            self.namn = namn
            self.identifikation = int(id)
            self.kontext = kontext if isinstance(kontext, list) else [kontext]
            self.beskrivning = beskrivning
            self.antal_sökningar = int(antal_sökningar)
            self.låntagare = ""
        return {
            "name": self.name,
                kontext_str = ", ".join(self.kontext)
                utlånad_str = f"Utlånad till: {self.låntagare}" if self.låntagare else "Ej utlånad"
                return (f"Namn: {self.namn}\nID: {self.identifikation}\nKontext: {kontext_str}\n"
                        f"Beskrivning: {self.beskrivning}\nAntal sökningar: {self.antal_sökningar}\n{utlånad_str}")
            "description": self.description,
            "context": self.context
                return {
                    "namn": self.namn,
                    "identifikation": self.identifikation,
                    "kontext": self.kontext,
                    "beskrivning": self.beskrivning,
                    "antal_sökningar": self.antal_sökningar,
                    "låntagare": self.låntagare
                }
            data["identification"],
            data["description"],
            data["context"]
                return Museumföremål(
                    data["namn"],
                    data["identifikation"],
                    data["beskrivning"],
                    data["kontext"],
                    data.get("antal_sökningar", 0),
                    data.get("låntagare", "")
                )
    for i in range(1, 51)
]
                if ny_kontext:
                    self.kontext = ny_kontext if isinstance(ny_kontext, list) else [ny_kontext]
                if ny_beskrivning:
                    self.beskrivning = ny_beskrivning
                return self

# Spara alla föremål i en lista av dictionaries
                return sum(self.beskrivning.lower().count(ord.lower()) for ord in sökord_lista)
alla_dicts = [obj.to_dict() for obj in exempel_foremal]

                self.antal_sökningar += 1
# Spara till JSON-fil
with open("exempel_foremal.json", "w", encoding="utf-8") as f:
    json.dump(alla_dicts, f, ensure_ascii=False, indent=2)

# Ladda från JSON-fil
with open("exempel_foremal.json", "r", encoding="utf-8") as f:
    laddade_dicts = json.load(f)

# Sök efter föremål med ett visst namn
namn_att_soka = "Föremål10"
resultat = [obj for obj in laddade_dicts if obj["name"] == namn_att_soka]
print(f"Sökresultat för {namn_att_soka}: {resultat}")
föremål1 = Museumföremål("Mona Lisa", "001", "En berömd målning av Leonardo da Vinci.", "Konst")

# Funktion som kör programmet
def main():
    menu()
    menu_choice = input("Välj ett alternativ: ").lower()
    if menu_choice == "e":
        print("Avslutar programmet.")
    else:
        excecute(menu_choice)



def print_meny():
    print("Meny:")
    print("s - Sök föremål")
    print("n - Lägg till föremål")
    print("b - Ta bort föremål")
    print("u - Uppdatera föremål")
    print("e - Avsluta")

def print_sokmeny():
    print("Sökalternativ:")
    print("n - Sök efter namn")
    print("s - Sök efter kontext")
    print("b - Sök i beskrivning")
    print("t - Tillbaka")

def run_foremal_program():
    # Ladda befintliga föremål från fil eller starta med tom lista
    try:
        with open("exempel_foremal.json", "r", encoding="utf-8") as f:
            alla_dicts = json.load(f)
    except FileNotFoundError:
        alla_dicts = []

    while True:
        print_startmeny()
        val = input("Välj ett alternativ: ").lower()
        if val == "n":
            namn = input("Namn: ")
            id_ = input("ID: ")
            beskrivning = input("Beskrivning: ")
            kontext = input("Kontext: ")
            nytt_obj = Museumföremål(namn, id_, beskrivning, kontext)
            alla_dicts.append(nytt_obj.to_dict())
            with open("exempel_foremal.json", "w", encoding="utf-8") as f:
                json.dump(alla_dicts, f, ensure_ascii=False, indent=2)
            print("Föremål tillagt!")
        elif val == "s":
            while True:
                print_sokmeny()
                sokval = input("Välj sökalternativ: ").lower()
                if sokval == "n":
                    namn_att_soka = input("Ange namn att söka efter: ")
                    resultat = [obj for obj in alla_dicts if namn_att_soka.lower() in obj["name"].lower()]
                    print(f"Sökresultat för '{namn_att_soka}':")
                    for obj in resultat:
                        print(obj)
                    if not resultat:
                        print("Inget föremål hittades.")
                elif sokval == "s":
                    kontext_att_soka = input("Ange kontext att söka efter: ")
                    resultat = [obj for obj in alla_dicts if kontext_att_soka.lower() in obj["context"].lower()]
                    print(f"Sökresultat för kontext '{kontext_att_soka}':")
                    for obj in resultat:
                        print(obj)
                    if not resultat:
                        print("Inget föremål hittades.")
                elif sokval == "b":
                    beskrivning_att_soka = input("Ange text att söka i beskrivningar: ")
                    resultat = [obj for obj in alla_dicts if beskrivning_att_soka.lower() in obj["description"].lower()]
                    print(f"Sökresultat för beskrivning '{beskrivning_att_soka}':")
                    for obj in resultat:
                        print(obj)
                    if not resultat:
                        print("Inget föremål hittades.")
                elif sokval == "t":
                    break
                else:
                    print("Ogiltigt val.")
        elif val == "b":
            namn_att_ta_bort = input("Ange namnet på föremålet att ta bort: ")
            nya_dicts = [obj for obj in alla_dicts if obj["name"] != namn_att_ta_bort]
            if len(nya_dicts) < len(alla_dicts):
                alla_dicts = nya_dicts
                with open("exempel_foremal.json", "w", encoding="utf-8") as f:
                    json.dump(alla_dicts, f, ensure_ascii=False, indent=2)
                print("Föremål borttaget!")
            else:
                print("Föremålet finns inte.")
        elif val == "e":
            print("Avslutar föremålsprogrammet.")
            break
        else:
            print("Ogiltigt val.")

if __name__ == "__main__":
    # Kör det vanliga programmet eller det nya föremålsprogrammet
    # main()  # Avkommentera denna rad om du vill köra gamla menyn
    run_foremal_program()





'''
def search_menu():
    print("Sökalternativ:")
    print("n - Sök efter namn")
    print("s - Sök efter kontext")
    print("b - Sök i beskrivning")
    print("t - Tillbaka")

def menu():
    print("Meny:")
    print("s - Sök föremål")
    print("n - Lägg till föremål")
    print("b - Ta bort föremål")
    print("e - Avsluta")

def search_objects():
    while True:
        search_menu()
        key = input("Välj sökalternativ: ").lower()
        if key == "n":
            namn = input("Ange namn att söka efter: ")
            found = [obj for obj in objects.values() if namn.lower() in obj.name.lower()]
            if found:
                for obj in found:
                    print(obj)
            else:
                print("Inget föremål hittades.")
        elif key == "s":
            kontext = input("Ange kontext att söka efter: ")
            found = [obj for obj in objects.values() if kontext.lower() in obj.context.lower()]
            if found:
                for obj in found:
                    print(obj)
            else:
                print("Inget föremål hittades.")
        elif key == "b":
            beskrivning = input("Ange text att söka i beskrivningar: ")
            found = [obj for obj in objects.values() if beskrivning.lower() in obj.description.lower()]
            if found:
                for obj in found:
                    print(obj)
            else:
                print("Inget föremål hittades.")
        elif key == "t":
            break
        else:
            print("Ogiltigt val.")



def name_exists(objects, name):
        object_dict = load_from_file()
        while True:
            menu()
            key = input("Välj ett alternativ: ").lower()
            if key == "s":
                search_objects(object_dict)
            elif key == "n":
                print("Vad vill du lägga till?:")
                namn = input("Namn: ")
                identifikationsnummer = input("Identifikationsnummer: ")
                beskrivning = input("Beskrivning: ")
                kontext = input("Kontext: ")
                if name_exists(object_dict, namn):
                    print("Ett föremål med detta namn finns redan.")
                else:
                    new_object = Museumföremål(namn, identifikationsnummer, beskrivning, kontext)
                    object_dict[namn] = new_object
                    save_to_file(object_dict)
                    print("Föremål tillagt!")
            elif key == "b":
                ta_bort = input("Ange namnet på föremålet att ta bort: ")
                if name_exists(object_dict, ta_bort):
                    del object_dict[ta_bort]
                    save_to_file(object_dict)
                    print("Föremål borttaget!")
                else:
                    print("Föremålet finns inte.")
            elif key == "e":
                save_to_file(object_dict)
                print("Avslutar programmet.")
                break
            else:
                print("Ogiltigt val.")

def excecute(menu_choice):
    object_dict = load_from_file()
    if menu_choice == "s":
        search_objects(object_dict)
    elif menu_choice == "n":
        print("Vad vill du lägga till?:")
        namn = input("Namn: ")
        identifikationsnummer = input("Identifikationsnummer: ")
        beskrivning = input("Beskrivning: ")
        kontext = input("Kontext: ")
        if name_exists(object_dict, namn):
            print("Ett föremål med detta namn finns redan.")
        else:
            new_object = Museumföremål(namn, identifikationsnummer, beskrivning, kontext)
            object_dict[namn] = new_object
            save_to_file(object_dict)
            print("Föremål tillagt!")
    elif menu_choice == "b":
        ta_bort = input("Ange namnet på föremålet att ta bort: ")
        if name_exists(object_dict, ta_bort):
            del object_dict[ta_bort]
            save_to_file(object_dict)
            print("Föremål borttaget!")
        else:
            print("Föremålet finns inte.")
    else:
        print("Ogiltigt val.")

'''