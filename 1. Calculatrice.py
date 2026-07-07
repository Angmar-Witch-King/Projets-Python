# Projet Calculatrice

# Création d'une boucle avec "while True"
while True:
# "float" permets au script d'afficher des nombres décimaux. "int" n'en est pas capable.
    a = float(input("Entrez le premier nombre/chiffre : "))
    operation = input("Choisissez l'opération que vous souhaitez faire : +, -, *, / : ")
    b = float(input("Entrez le deuxième nombre/chiffre : "))

    if operation == "+":
        print("Resultat : ", a + b)
    elif operation == "-":
        print("Résultat ; ", a - b)
    elif operation == "*":
        print("Résultat : ", a * b)
    elif operation == "/":
        if b != 0:
            print("Résulat : ", a / b)
        else:
            print("C'est pas un peu compliquer de diviser par 0 ?")

    else:
        print("Opération incorrecte !")

    continuer = input("Désirez-vous continuer ? (o/n) ")

    if continuer.lower() != "o":
        print("Bye bye")
        break