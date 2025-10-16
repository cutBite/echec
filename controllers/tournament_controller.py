from models.tournament import Tournament
from services.data_manager import DataManager
from controllers.pair_controller import PairController
from models.round import Round


class TournamentController:

    def __init__(self):
        self.tournois = []
        self.db = DataManager()

    def creer_tournoi(self):
        print("\n======= CRÉATION D'UN NOUVEAU TOURNOI =======")
        nom = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date = input("Date (JJ/MM/AAAA) : ")
        controle_temps = input("Contrôle du temps (bullet / blitz / rapide) : ")
        description = input("Description : ")

        tournoi = Tournament(nom, lieu, date, controle_temps, description)
        self.tournois.append(tournoi)

        print(f"Tournoi '{nom}' créé avec succès !")

    def sauvegarder_tournois(self):
        self.db.sauvegarder_tournois(self.tournois)
        print("Tournois sauvegardés avec succès !")

    def charger_tournois(self):
        self.tournois = self.db.charger_tournois()
        print(f"{len(self.tournois)} tournoi(s) chargé(s) depuis la base.")

    def lancer_tour(self, tournoi: Tournament):
        """Lance un tour pour un tournoi donné."""
        if len(tournoi.joueurs) != 8:
            print("Le tournoi doit contenir exactement 8 joueurs.")
            return

        print("\n====== LANCEMENT DU PREMIER TOUR ======")
        pair_controller = PairController()
        matchs = pair_controller.generer_paires_premier_tour(tournoi.joueurs)

        tour = Round("Tour 1")
        tour.liste_matchs = matchs

        print("\nSaisie des résultats :")
        for match in matchs:
            print(f"{match.joueur1.prenom} {match.joueur1.nom} vs {match.joueur2.prenom} {match.joueur2.nom}")
            try:
                match.score1 = float(input(f"Score de {match.joueur1.prenom} : "))
                match.score2 = float(input(f"Score de {match.joueur2.prenom} : "))
            except ValueError:
                print("Entrée invalide. Les scores doivent être des nombres (0, 0.5 ou 1).")
                return

        tournoi.liste_tours.append(tour)
        print("\nPremier tour terminé et ajouté au tournoi.")
