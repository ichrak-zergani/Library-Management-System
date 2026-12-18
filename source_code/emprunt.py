
from connection import connecte_db

class Emprunt:
    def __init__(self, id_emprunt, date_emprunt,date_retour_prevue, date_retour_reelle, statut, id_livre, id_lecteur):
        self.id_emprunt = id_emprunt
        self.date_emprunt = date_emprunt
        self.date_retour_prevue = date_retour_prevue
        self.date_retour_reelle = date_retour_reelle
        self.statut = statut
        self.id_livre = id_livre
        self.id_lecteur = id_lecteur
        