
import json

class Museumföremål:
    def __init__(self, identifikation: str, namn: str, beskrivning: str, kontexter: list, antal_sökningar: int = 0, utlånad_till: str = ""):
        self.namn = namn
        self.identifikation = identifikation
        self.kontexter = kontexter
        self.beskrivning = beskrivning
        self.antal_sökningar = antal_sökningar
        self.låntagare = utlånad_till
    
    def to_dict(self):
        return {
            "namn": self.namn,
            "identifikation": self.identifikation,
            "kontexter": self.kontexter,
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
            kontexter=data["kontexter"],
            antal_sökningar=data.get("antal_sökningar", 0),
            utlånad_till=data.get("låntagare", "")
        )

    def __str__(self):
        return f"ID: {self.identifikation}, Namn: {self.namn}, Beskrivning: {self.beskrivning}, Kontexter: {self.kontexter}, Antal sökningar: {self.antal_sökningar}, Utlånad till: {self.låntagare}"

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


def lagra_föremål(filename, föremål_dict):
    data = [obj.to_dict() for obj in föremål_dict.values()]
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def läs_in_föremål(filename):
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
        lagra_föremål("föremål.json", föremål_dict)
    else:
        print(f"Inget föremål hittades med ID {id}.")

def lägg_till_föremål(föremål_dict, id, namn, beskrivning, kontexter):
    if id in föremål_dict:
        print(f"Ett föremål med ID {id} finns redan.")
    else:
        föremål_dict[id] = Museumföremål(id, namn, beskrivning, kontexter)
        lagra_föremål("föremål.json", föremål_dict)
        print(f"Föremål '{namn}' har lagts till med ID {id}. {föremål_dict[id].__str__()}")


def meny():
    print(50 * "-")
    print("Museets hjälpreda!")
    print("S - Sök efter föremål")
    print("N - Nytt föremål")
    print("T - Ta bort föremål")
    print("U - Uppdatera kontext/beskrivning av föremål")
    print("L - Ändra lånestatus för föremål")
    print("A - Avsluta")
    print(50 * "-")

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
        if val in ['S', 'N', 'T', 'U', 'L', 'A']:
            return val
        print("Ogiltigt val, försök igen.")

def sökmemy():
    print(50 * "-")
    print("Museets sökfunktion!")
    print("N - Söka på föremålsnamn")
    print("S - Sök föremål utifrån sammanhang (kontext)")
    print("B - Fritextsöka i föremålsbeskrivningar")
    print("T - Tillbaka till huvudmenyn")
    print(50 * "-")

def filter_av_utlånade(föremål_dict):
    filtrering = få_str_input("Vill du filtrera bort utlånade föremål? (J/N): ").upper()
    filtrerad_dict = {}
    if filtrering == 'J':
        for föremål in list(föremål_dict.values()):
            if föremål.låntagare == "":
                filtrerad_dict[föremål.identifikation] = föremål
        return filtrerad_dict
    elif filtrering == 'N':
        return föremål_dict
    else:
        print("Ogiltigt val, inga föremål kommer att filtreras bort.")
        return föremål_dict


def sökval():
    while True:
        sökmemy()
        val = input("Välj ett sökalternativ: ").upper()
        if val in ['N', 'S', 'B', 'T']:
            return val
        print("Ogiltigt val, försök igen.")

def sökning (val):
    if val == 'N':
        namn_sökning()
    elif val == 'S':
        kontext_sökning()
    elif val == 'B':
        beskrivning_sökning()
    elif val == 'T':
        meny()
        return

def namn_sökning():
    filtrerad_föremål_dict = filter_av_utlånade(föremål_dict)
    sökord = få_str_input("Ange sökord för föremålsnamn:")
    resultat = []
    for föremål in filtrerad_föremål_dict.values():
        if sökord.lower() in föremål.namn.lower():
            resultat.append(föremål)
            föremål.öka_sökningar()
    if resultat:
        print("Sökresultat:")
        for item in resultat:
            print(item)
    else:
        print("Inga föremål hittades med det angivna namnet.")

def kontext_sökning():
    filtrerad_föremål_dict = filter_av_utlånade(föremål_dict)
    sökord = få_str_input("Ange sökord för kontext:")
    resultat = []
    for föremål in filtrerad_föremål_dict.values():
        if any(sökord.lower() in kontext.lower() for kontext in föremål.kontexter):
            resultat.append(föremål)
            föremål.öka_sökningar()
    if resultat:
        print("Sökresultat:")
        for item in resultat:
            print(item)
    else:
        print("Inga föremål hittades med det angivna kontext-sökordet.")

def beskrivning_sökning():
    filtrerad_föremål_dict = filter_av_utlånade(föremål_dict)
    sökord = få_str_input("Ange sökord för beskrivning:")
    sökord_lista = sökord.split()
    resultat = []
    for föremål in filtrerad_föremål_dict.values():
        if any(sökord.lower() in word.lower() for word in föremål.beskrivning.split() for sökord in sökord_lista):
            relevans = föremål.beräkna_relevans(sökord_lista)
            föremål.öka_sökningar()
            resultat.append((föremål, relevans))
    if resultat:
        print("Sökresultat:")
        sorterade_resultat = sorted(resultat, key=lambda x: x[1], reverse=True)
        for item, relevans in sorterade_resultat:
            print(f"{item}, Relevans: {relevans}")
    else:
        print("Inga föremål hittades med det angivna beskrivnings-sökordet.")

def generera_id(föremål_dict):
    if föremål_dict:
        max_id = max(int(i) for i in föremål_dict.keys())
        return str(max_id + 1).zfill(5)
    else:
        return "00000"

föremål_dict = läs_in_föremål("föremål.json")

def huvudprogram():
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
            id = få_str_input("Ange ID för det föremål du vill ta bort:")
            if id == "":
                print("ID kan inte vara tomt.")
                continue
            if len(id) != 5:
                print("ID måste vara ett 5-siffrigt nummer.")
                continue
            ta_bort_föremål(föremål_dict, id)
            print (f"Föremål med ID {id}, har tagits bort.")
        elif val == 'U':
            id = få_str_input("Ange ID för det föremål du vill uppdatera:")
            if id == "":
                print("ID kan inte vara tomt.")
                continue
            if len(id) != 5:
                print("ID måste vara ett 5-siffrigt nummer.")
                continue
            if id in föremål_dict:
                ny_beskrivning = få_str_input("Ange ny beskrivning (lämna tomt för att behålla nuvarande):")
                ny_kontext_input = få_str_input("Ange nya kontexter (separera med kommatecken, lämna tomt för att behålla nuvarande):")
                ny_kontext = [k.strip() for k in ny_kontext_input.split(",")] if ny_kontext_input else None
                ny_beskrivning = ny_beskrivning if ny_beskrivning else None
                föremål_dict[id].uppdatera_information(ny_beskrivning, ny_kontext)
                lagra_föremål("föremål.json", föremål_dict)
                print(f"Föremål med ID {id} har uppdaterats och sparats.")
            else:
                print(f"Inget föremål hittades med ID {id}.")
        elif val == 'L':
            id = få_str_input("Ange ID för det föremål du vill ändra lånestatus på:")
            if id == "":
                print("ID kan inte vara tomt.")
                continue
            if len(id) != 5:
                print("ID måste vara ett 5-siffrigt nummer.")
                continue
            if id in föremål_dict:
                nuvarande_status = föremål_dict[id].låntagare
                if nuvarande_status == "":
                    låntagare = få_str_input("Ange namn på låntagare:")
                    föremål_dict[id].låntagare = låntagare
                    print(f"Föremål med ID {id} har lånats ut till {låntagare}.")
                else:
                    föremål_dict[id].låntagare = ""
                    print(f"Föremål med ID {id} har återlämnats och är nu tillgängligt.")
                lagra_föremål("föremål.json", föremål_dict)
            else:
                print(f"Inget föremål hittades med ID {id}.")
        elif val == 'A':
            print("Avslutar programmet. Alla ändringar har sparats.")
            break
        lagra_föremål("föremål.json", föremål_dict)


if __name__ == "__main__":
    huvudprogram()
