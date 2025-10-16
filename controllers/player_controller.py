from models.player import Player
from services.data_manager import DataManager


class PlayerController:

    def __init__(self):
        self.joueurs = []
        self.db = DataManager()

    def ajouter_joueur(self):
        print("\n====== AJOUT D'UN NOUVEAU JOUEUR =======")
        nom = input("Nom de famille : ")
        prenom = input("Prénom : ")
        date_naissance = input("Date de naissance (JJ/MM/AAAA) : ")
        sexe = input("Sexe (M/F) : ")
        classement = input("Classement (nombre positif) : ")

        joueur = Player(nom, prenom, date_naissance, sexe, int(classement))
        self.joueurs.append(joueur)

        print(f"Joueur {prenom} {nom} ajouté avec succès !")

    def sauvegarder_joueurs(self):
        self.db.sauvegarder_joueurs(self.joueurs)
        print("Joueurs sauvegardés avec succès !")

    def charger_joueurs(self):
        self.joueurs = self.db.charger_joueurs()
        print(f"{len(self.joueurs)} joueur(s) chargé(s) depuis la base.")
