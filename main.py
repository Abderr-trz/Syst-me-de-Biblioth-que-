from bibliotheque import Bibliotheque

def afficher_menu():
    print("\n--- Gestion de la Bibliothèque ---")
    print("1. Ajouter un livre")
    print("2. Supprimer un livre")
    print("3. Lister tous les livres")
    print("4. Sauvegarder dans un fichier")
    print("5. Charger depuis un fichier")
    print("6. Quitter")


def main():
    biblio = Bibliotheque()

    while True:
        afficher_menu()
        choix = input("Entrez votre choix : ")

        if choix == "1":
            titre = input("Titre du livre : ")
            auteur = input("Auteur du livre : ")
            annee = input("Année de publication : ")
            try:
                annee = int(annee)
                biblio.ajouter_livre(titre, auteur, annee)
            except ValueError:
                print("L'année de publication doit être un nombre.")

        elif choix == "2":
            titre = input("Titre du livre à supprimer : ")
            biblio.supprimer_livre(titre)

        elif choix == "3":
            biblio.lister_livres()

        elif choix == "4":
            nom_fichier = input("Nom du fichier : ")
            biblio.sauvegarder_dans_fichier(nom_fichier)

        elif choix == "5":
            nom_fichier = input("Nom du fichier : ")
            biblio.charger_depuis_fichier(nom_fichier)

        elif choix == "6":
            print("Au revoir !")
            break

        else:
            print("Choix invalide, essayez encore.")


if __name__ == "__main__":
    main()