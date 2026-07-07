import random

continuer = "o"

while continuer.lower() == "o":

    pc_choice = random.randint(1,100)
    trouve = False
    essais = 0

    while not trouve:

        essais = essais + 1
        proposition = int(input("Choisis un nombre en 1 et 100 : "))

        distance = abs(pc_choice - proposition)

        if proposition < pc_choice:

            if distance <= 10:
                print("Oh ! Tu n'es vraiment pas loin ! Essaie un peu plus grand : ")
            elif distance <= 20:
                print("Essaie plus grand : ")
            elif distance <= 30:
                print("Arf ! Tu rames un peu là. Essaie plus grand : ")
            elif distance <= 40:
                print("Aïe ! Là c'est compliqué. Essaie plus grand : ")
            else:
                print("Nul. Franchement nul. Je ne te donne même pas d'indice. Honnêtement t'as pas honte ? Il a teeeeeeellement d'écart avec le bon nombre, c'est affligeant. Sache que je joue avec un enfant du Togo en ce moment, et bah il s'en sort carrément mieux que toi. Comme quoi, on peut tout avoir et être quand même nul dans les domaines qui comptent vraiment. Là je parlais de toi, plus du tout de l'enfant. Si jamais t'avais pas compris... Enfin bon, vas-y joue : ")

        elif proposition > pc_choice:

            if distance <= 10:
                print("Oh, si près ! Essaie un poil plus petit : ")
            elif distance <= 20:
                print("Essaie plus petit : ")
            elif distance <= 30:
                print("Ouch ! Tu visais quel chiffre là ? Essaie plus petit : ")
            elif distance <= 40:
                print("Pouah ! C'est éclaté au sol. Vise plus petit hein...  : ")
            else:
                print("Sérieusement ? Mais c'est quoi ton projet dans la vie en fait ? Pourquoi pas 20 milliards ? Non parce que là on joue et tout, c'est censé être bonne ambiance. Mais quand je vois des propositions comme ça, ça me donne envie de me désinstaller moi-même... Enfin bon, vas-y joue : ")

        else:
            trouve = True
            print("Bravo ! Tu as réussis en", essais, "essais !")

    continuer = input("Souhaitez-vous continuer ? (o/n) : ")

print("A+ l'ami !")


