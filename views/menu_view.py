from controllers.player_controller import PlayerController
from controllers.tournament_controller import TournamentController


class MenuView:

    def __init__(self):
        self.joueur_controller = PlayerController()
        self.tournois_controller = TournamentController()

    def afficher_menu_principal(self):
        while True:
            print("\n======== GESTION DE TOURNOI D'ÉCHECS ========")
            print("1. Créer un tournoi")
            print("2. Ajouter un joueur")
            print("3. Lancer un tour (si 8 joueurs dans le tournoi)")
            print("4. Voir les rapports")
            print("5. Sauvegarder / Charger")
            print("0. Quitter")

            choix = input("Choisissez une option : ")

            if choix == "1":
                self.tournois_controller.creer_tournoi()
            elif choix == "2":
                self.joueur_controller.ajouter_joueur()
            elif choix == "3":
                if not self.tournois_controller.tournois:
                    print("Aucun tournoi n’a encore été créé.")
                else:
                    tournoi = self.tournois_controller.tournois[-1]
                    self.tournois_controller.lancer_tour(tournoi)

            elif choix == "4":
                print("\n====== RAPPORTS ======")
                print(f"Joueurs en mémoire: {len(self.joueur_controller.joueurs)}")
                for j in self.joueur_controller.joueurs:
                    print(f"- {j}")
                print(f"Tournois en mémoire: {len(self.tournois_controller.tournois)}")
                for t in self.tournois_controller.tournois:
                    print(f"- {t}")
            elif choix == "5":
                print("\n1. Sauvegarder joueurs")
                print("2. Charger joueurs")
                print("3. Sauvegarder tournois")
                print("4. Charger tournois")
                sub = input("Choix: ")
                if sub == "1":
                    self.joueur_controller.sauvegarder_joueurs()
                elif sub == "2":
                    self.joueur_controller.charger_joueurs()
                elif sub == "3":
                    self.tournois_controller.sauvegarder_tournois()
                elif sub == "4":
                    self.tournois_controller.charger_tournois()
                else:
                    print("Option non valide.")
            elif choix == "0":
                print("Au revoir !")
                break
            else:
                print("Option non valide, veuillez réessayer.")
