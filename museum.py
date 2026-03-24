

class Museumföremål:
    def __init__(self, identifikation: str, namn: str, beskrivning: str, kontexter: list, antal_sökningar: int = 0, utlånad_till: str = ""):
        self.namn = namn
        self.identifikation = identifikation
        self.kontext = kontexter
        self.beskrivning = beskrivning
        self.antal_sökningar = antal_sökningar
        self.låntagare = utlånad_till
    
    def to_dict(self):
        return {
            "namn": self.namn,
            "identifikation": self.identifikation,
            "kontext": self.kontext,
            "beskrivning": self.beskrivning,
            "antal_sökningar": self.antal_sökningar,
            "låntagare": self.låntagare
            }


    @classmethod
    def from_dict(cls, data):
        return cls(
            identifikation=data["identifikation"],
            namn=data["namn"],
            beskrivning=data["beskrivning"],
            kontexter=data["kontext"],
            antal_sökningar=data.get("antal_sökningar", 0),
            utlånad_till=data.get("låntagare", "")
        )

    def __str__(self):
        return f"ID: {self.identifikation}, Namn: {self.namn}, Beskrivning: {self.beskrivning}, Kontexter: {self.kontext}, Antal sökningar: {self.antal_sökningar}, Utlånad till: {self.låntagare}"

    def uppdatera_information(self, ny_beskrivning = None, ny_kontexter = None):
        if ny_beskrivning is not None:
            self.beskrivning = ny_beskrivning
        if ny_kontexter is not None:
            self.kontexter = ny_kontexter

    def beräkna_relevans(self, sökord_lista):
            relevans = 0
            for sökord in sökord_lista:
                for word in self.beskrivning.split():
                    if sökord.lower() == word.lower():
                        relevans += 1
            return relevans

    def öka_sökningar(self):
        self.antal_sökningar += 1 
    
import json

def lagra_föremål(filename, föremål_dict):
    data = [obj.to_dict() for obj in föremål_dict.values()]
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def läs_in_föremål(filename, föremål_dict):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {item["identifikation"]: Museumföremål.from_dict(item) for item in data}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print(f"Filen {filename} är inte en giltig JSON-fil.")
        return {}


def ta_bort_föremål(föremål_dict, id):
    if id in föremål_dict:
        del föremål_dict[id]
        print(f"Föremål med ID {id} har tagits bort.")
    else:
        print(f"Inget föremål hittades med ID {id}.")

def lägg_till_föremål(föremål_dict, id, namn, beskrivning, kontexter):
    if id in föremål_dict:
        print(f"Ett föremål med ID {id} finns redan.")
    else:
        föremål_dict[id] = Museumföremål(id, namn, beskrivning, kontexter)
        print(f"Föremål '{namn}' har lagts till med ID {id}. {föremål_dict[id].__str__()}")


def meny():
    print("Museets hjälpreda!")
    print("S - Sök efter föremål")
    print("N - Nytt föremål")
    print("T - Ta bort föremål")
    print("U - Uppdatera kontext/beskrivning av föremål")
    print("A - Avsluta")


def sökmemy():
    print("Museets sökfunktion!")
    print("N - Söka på föremålsnamn")
    print("S - Sök föremål utifrån sammanhang (kontext)")
    print("B - Fritextsöka i föremålsbeskrivningar")
    print("T - Tillbaka till huvudmenyn")

def få_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Vänligen ange ett giltigt heltal.")

def få_str_input(prompt):
    while True:
        value = input(prompt).strip()
        return value

def menyval():
    while True:
        meny()
        val = input("Välj ett alternativ: ").upper()
        if val in ['S', 'N', 'T', 'U', 'A']:
            return val
        print("Ogiltigt val, försök igen.")

def sökval():
    while True:
        sökmemy()
        val = input("Välj ett sökalternativ: ").upper()
        if val in ['N', 'S', 'B', 'T']:
            return val
        print("Ogiltigt val, försök igen.")

def sökning (val):
    if val == 'N':
        sök_namn()
    elif val == 'S':
        sök_kontext()
    elif val == 'B':
        sök_beskrivning()
    elif val == 'T':
        meny()
        return

def namn_sökning():
    sökord = få_str_input("Ange sökord för föremålsnamn:")
    resultat = []
    for föremål in föremål_dict.values():
        if sökord.lower() in föremål.namn.lower():
            resultat.append(föremål)
    if resultat:
        print("Sökresultat:")
        for item in resultat:
            print(item)
    else:
        print("Inga föremål hittades med det angivna namnet.")

def kontext_sökning():
    sökord = få_str_input("Ange sökord för kontext:")
    resultat = []
    for föremål in föremål_dict.values():
        if any(sökord.lower() in kontext.lower() for kontext in föremål.kontext):
            resultat.append(föremål)
    if resultat:
        print("Sökresultat:")
        for item in resultat:
            print(item)
    else:
        print("Inga föremål hittades med det angivna kontext-sökordet.")

def beskrivning_sökning():
    sökord = få_str_input("Ange sökord för beskrivning:")
    sökord_lista = sökord.split()
    resultat = []
    for föremål in föremål_dict.values():
        if any(ord.lower() in föremål.beskrivning.lower() for ord in sökord_lista):
            resultat.append((föremål, föremål.beräkna_relevans(sökord_lista)))

    if resultat:
        print("Sökresultat:")
        sorterade_resultat = sorted(resultat, key=lambda x: x[1], reverse=True)
        for item, relevans in sorterade_resultat:
            print(item, relevans)
    else:
        print("Inga föremål hittades med det angivna beskrivnings-sökordet.")

def generera_id(föremål_dict):
    if föremål_dict:
        max_id = max(int(i) for i in föremål_dict.keys())
        return str(max_id + 1).zfill(5)
    else:
        return "00000"

def huvudprogram():
    läs_in_föremål("föremål.json", föremål_dict={})
    while True:
        val = menyval()
        if val == 'S':
            sökning(sökval())
        elif val == 'N':
            id = generera_id(föremål_dict)
            print (f"Genererat ID för nytt föremål: {id}")
            namn = få_str_input("Ange namn för det nya föremålet:")
            beskrivning = få_str_input("Ange beskrivning för det nya föremålet:")
            kontexter_input = få_str_input("Ange kontexter för det nya föremålet (separera med kommatecken):")
            kontexter = [k.strip() for k in kontexter_input.split(",")]
            lägg_till_föremål(föremål_dict, id, namn, beskrivning, kontexter)
        elif val == 'T':
            id = få_int_input("Ange ID för det föremål du vill ta bort:")
            ta_bort_föremål(föremål_dict, id)
            print (f"Föremål med ID {id}, har tagits bort.")
        elif val == 'U':
            id = få_int_input("Ange ID för det föremål du vill uppdatera:")
            if id in föremål_dict:
                ny_beskrivning = få_str_input("Ange ny beskrivning (lämna tomt för att behålla nuvarande):")
                ny_kontext_input = få_str_input("Ange nya kontexter (separera med kommatecken, lämna tomt för att behålla nuvarande):")
                ny_kontext = [k.strip() for k in ny_kontext_input.split(",")] if ny_kontext_input else None
                föremål_dict[id].uppdatera_information(ny_beskrivning if ny_beskrivning else None, ny_kontext)
                print(f"Föremål med ID {id} har uppdaterats.")
            else:
                print(f"Inget föremål hittades med ID {id}.")
        elif val == 'A':
            lagra_föremål("föremål.json", föremål_dict)
            print("Avslutar programmet. Alla ändringar har sparats.")
            break

if __name__ == "__main__":
    huvudprogram()
