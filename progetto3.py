# Progetto d’Esame – Analisi di un Sistema di Prenotazione Viaggi

# Scenario Reale
# Un’agenzia di viaggi online vuole realizzare un sistema informatico per gestire le prenotazioni dei clienti.Il sistema deve permettere di: memorizzare le informazioni dei clienti e dei viaggi prenotati,
# calcolare statistiche sulle vendite,
# analizzare i dati con strumenti avanzati,
# visualizzare i risultati in forma grafica.

# Parte 1 – Variabili e Tipi di Dati

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ===========================
# VARIABILI
# ===========================

nome = "Paolo"
eta = 54
saldo = 2100
vip = True

#lista
destinazioni = [
    "Parigi",
    "Tokyo",
    "New York",
    "Il Cairo",
    "Roma"
]

#dizionario
prezzi_destinazioni = {
    "Parigi": 700,
    "Tokyo": 1800,
    "New York": 1500,
    "Il Cairo": 900,
    "Roma": 500
}

# Parte 2 – Programmazione ad Oggetti (OOP)

class Cliente:

    def __init__(self, nome, eta, vip):
        self.nome = nome
        self.eta = eta
        self.vip = vip

    def stampa_info(self):
        print("Cliente:", self.nome)
        print("Età:", self.eta)
        print("VIP:", self.vip)
        print()   # riga vuota

cliente1 = Cliente("Anna",28,True)
cliente2 = Cliente("Paolo", 54, True)
cliente3 = Cliente("Giulia", 30, False)

cliente1.stampa_info()
cliente2.stampa_info()
cliente3.stampa_info()

class Viaggio:
    def __init__(self, destinazione, prezzo, giorni):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.giorni = giorni

viaggio1 = Viaggio("Parigi", 700, 10)
viaggio2 = Viaggio("Tokyo", 1800, 20)
viaggio3 = Viaggio("New York", 1500, 15)

class Prenotazione:

    def __init__(self, cliente, viaggio):
        self.cliente = cliente
        self.viaggio = viaggio

    def calcola_importo(self):

        if self.cliente.vip:
            return self.viaggio.prezzo * 0.90
        else:
            return self.viaggio.prezzo

    def dettagli(self):

        print("\n----- PRENOTAZIONE -----")

        self.cliente.stampa_info()
        print("Destinazione:", self.viaggio.destinazione,)
        print("Durata:", self.viaggio.giorni)
        print("prezzo finale:",self.calcola_importo())

prenotazione1 = Prenotazione(cliente1, viaggio1)
prenotazione2 = Prenotazione(cliente2, viaggio2)
prenotazione3 = Prenotazione(cliente3, viaggio3)

prenotazione1.dettagli()
prenotazione2.dettagli()
prenotazione3.dettagli()

# Parte 3, NumPy: Genera un array NumPy di 100 prenotazioni simulate, con prezzi casuali fra 200 e 2000 €.

import numpy as np

# Generazione di 100 prezzi casuali tra 200 e 2000 euro
prezzi = np.random.randint(200, 2001, 100)

# Calcoli statistici
media = np.mean(prezzi)
minimo = np.min(prezzi)
massimo = np.max(prezzi)
dev_std = np.std(prezzi)

# Percentuale di prenotazioni sopra la media
percentuale = (np.sum(prezzi > media) / len(prezzi)) * 100

# Stampa dei risultati
print("Prezzi simulati:")
print(prezzi)

print("\nStatistiche:")
print("Prezzo medio:", media)
print("Prezzo minimo:", minimo)
print("Prezzo massimo:", massimo)
print("Deviazione standard:", dev_std)
print(f"Percentuale sopra la media: {percentuale:.2f}%")

# Pandas

import pandas as pd
import numpy as np

# Creazione dati
clienti = []

for i in range(1,101):
    clienti.append(f"Cliente {i}")

destinazioni_prenotate = np.random.choice(destinazioni,100)

giorni = np.random.randint(1,32,100)

durata = np.random.randint(3,16,100)

# DataFrame
df = pd.DataFrame({

    "Cliente": clienti,

    "Destinazione": destinazioni_prenotate,

    "Prezzo": prezzi,

    "Giorno_Partenza": giorni,

    "Durata": durata

})

# Nuova colonna
df["Incasso"] = df["Prezzo"]

print(df.head())

# Analisi
incasso_totale = df["Incasso"].sum()

media_destinazione = df.groupby("Destinazione")["Incasso"].mean()

top3 = df["Destinazione"].value_counts().head(3)

print("\nIncasso totale:")
print(incasso_totale)

print("\nIncasso medio per destinazione:")
print(media_destinazione)

print("\nTop 3 destinazioni:")
print(top3)

# parte Grafici con Matplotlib
# 1. Grafico a barra

incasso_destinazione = df.groupby("Destinazione")["Incasso"].sum()

print(incasso_destinazione)   # Controlla il risultato

plt.figure(figsize=(8,5))

plt.bar(
    incasso_destinazione.index,
    incasso_destinazione.values
)

plt.title("Incasso totale per destinazione")

plt.xlabel("Destinazione")

plt.ylabel("Incasso (€)")

plt.tight_layout()   # sistema automaticamente gli spazi

plt.show()

# 2. Grafico a Linee

incasso_giornaliero = df.groupby("Giorno_Partenza")["Incasso"].sum()

plt.figure(figsize=(10,5))

plt.plot(
    incasso_giornaliero.index,
    incasso_giornaliero.values,
    marker="o"
)

plt.title("Andamento giornaliero degli incassi")

plt.xlabel("Giorno di partenza")

plt.ylabel("Incasso (€)")

plt.grid(True)

plt.show()

# 3. Grafico a Torta

vendite = df["Destinazione"].value_counts()

plt.figure(figsize=(7,7))

plt.pie(
    vendite.values,
    labels=vendite.index,
    autopct="%1.1f%%"
)

plt.title("Percentuale delle vendite per destinazione")

plt.show()

# PARTE 6 - ANALISI AVANZATA
# ==========================

# Dizionario categorie
categorie = {
    "Parigi": "Europa",
    "Roma": "Europa",
    "Tokyo": "Asia",
    "New York": "America",
    "Il Cairo": "Africa"
}

# Nuova colonna Categoria
df["Categoria"] = df["Destinazione"].map(categorie)

# Incasso totale per categoria
incasso_categoria = df.groupby("Categoria")["Incasso"].sum()

print("Incasso totale per categoria:")
print(incasso_categoria)

# Durata media per categoria
durata_media = df.groupby("Categoria")["Durata"].mean()

print("\nDurata media dei viaggi per categoria:")
print(durata_media)

# Salvataggio del DataFrame
df.to_csv("prenotazioni_analizzate.csv", index=False)

print("\nFile 'prenotazioni_analizzate.csv' salvato correttamente!")

# PARTE 7 - ESTENSIONI
# ==========================

# Funzione per trovare i clienti con più prenotazioni
def top_clienti(df, n):

    classifica = df["Cliente"].value_counts()

    return classifica.head(n)


print("Top 3 clienti con più prenotazioni:")

print(top_clienti(df,3))


# ==========================
# Grafico combinato
# ==========================

incasso_medio = df.groupby("Categoria")["Incasso"].mean()

durata_media = df.groupby("Categoria")["Durata"].mean()

plt.figure(figsize=(8,5))

plt.bar(
    incasso_medio.index,
    incasso_medio.values,
    label="Incasso medio"
)

plt.plot(
    durata_media.index,
    durata_media.values,
    marker="o",
    label="Durata media"
)

plt.title("Incasso medio e durata media per categoria")

plt.xlabel("Categoria")

plt.ylabel("Valori")

plt.legend()

plt.show()


