# Fonction pour additionner
def addition(a, b):
    return a + b

# Fonction pour soustraire
def soustraction(a, b):
    return a - b

# Fonction pour multiplier
def multiplication(a, b):
    return a * b

# Fonction pour diviser sans crash
def division(a, b):
    if b == 0:
        return "Erreur"
    return a / b

def afficher_menu():
    print("--- Menu Calculer ---")
    print("1. Calculs")
    print("2. Quitter")