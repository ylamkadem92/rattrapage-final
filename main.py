def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Erreur"
    return a / b

def afficher_menu():
    print("--- Menu Calculer ---")
    print("1. Calculs")
    print("2. Quitter")