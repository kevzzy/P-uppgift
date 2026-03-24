import tkinter as tk

root = tk.Tk()
root.title("Museum")

label = tk.Label(root, text="Välkommen till museet!")
label.pack(pady=20)

def klicka():
    print ("Du klickade på knappen!")

knapp = tk.Button(root, text="Klicka här", command=klicka)