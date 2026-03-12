#Fonction pour additionner
def addition(a, b):
    return a + b
#Fonction pour soustraire
def soustraction(a, b):
    return a - b
#Fonction pour multiplier
def multiplication(a, b):
    return a * b
#Fonction pour diviser
def division(a, b):
    if b == 0:
        return "Erreur : division par 0"
    return a / b

def afficher_menu():
    print("\n--- MA CALCULATRICE ---")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quitter")


if __name__ == "__main__":
    while True:
        afficher_menu()
        choix = input("Choisis une option (1-5) : ")

        if choix == "5":
            print("Bye !")
            break

        if choix in ["1", "2", "3", "4"]:
            num1 = float(input("Premier nombre : "))
            num2 = float(input("Deuxième nombre : "))

            if choix == "1":
                print("Résultat :", addition(num1, num2))
            elif choix == "2":
                print("Résultat :", soustraction(num1, num2))
            elif choix == "3":
                print("Résultat :", multiplication(num1, num2))
            elif choix == "4":
                print("Résultat :", division(num1, num2))
        else:
            print("Choix invalide !")