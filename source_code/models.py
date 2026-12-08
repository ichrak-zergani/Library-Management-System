# Classes qui représentent les entités du modèle de données

class Auteur:
    def __init__(self, id_auteur, nom, prenom, nationalite):
        self.id_auteur = id_auteur
        self.nom = nom
        self.prenom = prenom
        self.nationalite = nationalite

class Livre:
    def __init__(self, id_livre, titre, isbn, annee_publication, nombre_exemplaires, id_categorie):
        self.id_livre = id_livre
        self.titre = titre
        self.isbn = isbn
        self.annee_publication = annee_publication
        self.nombre_exemplaires = nombre_exemplaires
        self.id_categorie = id_categorie

class Categorie:
    def __init__(self, id_categorie, nom_categorie, description):
        self.id_categorie = id_categorie
        self.nom_categorie = nom_categorie
        self.description = description

class Lecteur:
    def __init__(self, id_lecteur, nom, prenom, email, telephone, date_inscription):
        self.id_lecteur = id_lecteur
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.telephone = telephone
        self.date_inscription = date_inscription

class Emprunt:
    def __init__(self, id_emprunt, date_emprunt,date_retour_prevue, date_retour_reelle, statut, id_livre, id_lecteur):
        self.id_emprunt = id_emprunt
        self.date_emprunt = date_emprunt
        self.date_retour_prevue = date_retour_prevue
        self.date_retour_reelle = date_retour_reelle
        self.statut = statut
        self.id_livre = id_livre
        self.id_lecteur = id_lecteur

class Ecrire:
    def __init__(self, id_auteur, id_livre):
        self.id_auteur = id_auteur
        self.id_livre = id_livre

