from livre import Livre
class Bibliotheque:
    def __init__(self):
        self.livres = []

    def ajouter_livre(self, titre, auteur, annee_publication):
        try:
            livre = Livre(titre, auteur, annee_publication)
            self.livres.append(livre)
            print(f"Le livre '{titre}' a été ajouté avec succès.")
        except ValueError as e:
            print(f"Erreur : {e}")

    def supprimer_livre(self, titre):
        try:
            for livre in self.livres:
                if livre.titre == titre:
                    self.livres.remove(livre)
                    print(f"Le livre '{titre}' a été supprimé avec succès.")
                    return
            raise ValueError(f"Le livre avec le titre '{titre}' n'existe pas.")
        except ValueError as e:
            print(f"Erreur : {e}")

    def lister_livres(self):
        if not self.livres:
            print("La bibliothèque est vide.")
        else:
            print("Liste des livres :")
            for livre in self.livres:
                print(f"- {livre}")

    def sauvegarder_dans_fichier(self, nom_fichier):
        try:
            with open(nom_fichier, "w") as fichier:
                for livre in self.livres:
                    fichier.write(f"{livre.titre},{livre.auteur},{livre.annee_publication}\n")
            print(f"Les livres ont été sauvegardés dans '{nom_fichier}'.")
        except Exception as e:
            print(f"Erreur lors de la sauvegarde : {e}")

    def charger_depuis_fichier(self, nom_fichier):
        try:
            with open(nom_fichier, "r") as fichier:
                self.livres = []
                for ligne in fichier:
                    titre, auteur, annee_publication = ligne.strip().split(",")
                    self.ajouter_livre(titre, auteur, int(annee_publication))
            print(f"Les livres ont été chargés depuis '{nom_fichier}'.")
        except FileNotFoundError:
            print(f"Erreur : Le fichier '{nom_fichier}' n'existe pas.")
        except Exception as e:
            print(f"Erreur lors du chargement : {e}")