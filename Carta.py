# Definire una funzione dove si gioca con tre carte (Una rossa e due nere).
# Si mescolano le tre carte il giocatore deve scegliere una carta. Se sceglie la carta rossa vince, altrimenti perde.

import random as rm

def carta():
    nome = str(input("Ciao e benvenuto al gioco delle tre carte! Quale è il tuo nome? "))
    print(f"Ottimo, {nome}! Forza, giochiamo!")
    carte = ["Rossa", "Nera", "Nera"]
    rm.shuffle(carte) 
    # Questa funzione è particolarmente utile perchè permette di mescolare 
    # gli elementi di una lista in modo casuale.
    print(f"Perfetto, {nome}! Le carte sono mescolate. Secondo te, dove si trova la rossa? (destra / centrale / sinistra) " )
    risposta = input().lower()
    if risposta == "destra":
        if carte[0] == "Rossa":
            print(f"Congratulazioni, {nome}! Hai vinto!")
        else:
            print(f"Mi dispiace, {nome}. Hai perso! La carta rossa era in posizione {carte.index('Rossa') + 1}.")
            # Il metodo .index() restituisce l'indice della prima occorrenza di un elemento di una lista.
            # In questo caso, restituisce l'indice della carta rossa. Aggiungendo +1, si ottiene la 
            # posizione umana (1, 2 o 3) invece dell'indice (0, 1 o 2).
    elif risposta == "centrale":
        if carte[1] == "Rossa":
            print(f"Congratulazioni, {nome}! Hai vinto!")
        else:
            print(f"Mi dispiace, {nome}. Hai perso! La carta rossa era in posizione {carte.index('Rossa') + 1}.")
    elif risposta == "sinistra":
        if carte[2] == "Rossa":
            print(f"Congratulazioni, {nome}! Hai vinto!")
        else:
            print(f"Mi dispiace, {nome}. Hai perso! La carta rossa era in posizione {carte.index('Rossa') + 1}.")
    else:
        print("Mi dispiace,hai perso.")


carta()