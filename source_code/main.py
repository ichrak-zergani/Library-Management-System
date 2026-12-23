from auteur import Auteur
from categorie import Categorie
from livre import Livre
from lecteur import Lecteur
from emprunt import Emprunt
from ecrire import Ecrire
from statistiques import Statistiques

# Saisie d'un nombre entier
def saisir_entier(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier !")

# Gestion des auteurs
def menu_auteur():
    while True:
        print("\n===== GESTION DES AUTEURS =====")
        print("1. Ajouter un auteur")
        print("2. Afficher les auteurs")
        print("3. Modifier un auteur")
        print("4. Supprimer un auteur")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            nationalite = input("Nationalité : ")
            auteur = Auteur(None, nom, prenom, nationalite)
            auteur.ajouter()

        elif choix == "2":
            Auteur.afficher()

        elif choix == "3":
            id_auteur = saisir_entier("ID auteur : ")
            nom = input("Nouveau nom : ")
            prenom = input("Nouveau prénom : ")
            nationalite = input("Nouvelle nationalité : ")
            auteur = Auteur(id_auteur, nom, prenom, nationalite)
            auteur.modifier()

        elif choix == "4":
            id_auteur = saisir_entier("ID auteur à supprimer : ")
            auteur = Auteur(id_auteur, None, None, None)
            auteur.supprimer()

        elif choix == "0":
            break

        else:
            print("Choix invalide !")

# Gestion des catégories
def menu_categorie():
    while True:
        print("\n===== GESTION DES CATÉGORIES =====")
        print("1. Ajouter une catégorie")
        print("2. Afficher les catégories")
        print("3. Modifier une catégorie")
        print("4. Supprimer une catégorie")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            nom = input("Nom catégorie : ")
            description = input("Description : ")
            categorie = Categorie(None, nom, description)
            categorie.ajouter()

        elif choix == "2":
            Categorie.afficher()

        elif choix == "3":
            id_categorie = saisir_entier("ID catégorie : ")
            nom = input("Nouveau nom : ")
            description = input("Nouvelle description : ")
            categorie = Categorie(id_categorie, nom, description)
            categorie.modifier()

        elif choix == "4":
            id_categorie = saisir_entier("ID catégorie : ")
            Categorie.supprimer(id_categorie)

        elif choix == "0":
            break

        else:
            print("Choix invalide !")


# Gestion des livres
def menu_livre():
    while True:
        print("\n===== GESTION DES LIVRES =====")
        print("1. Ajouter un livre")
        print("2. Afficher les livres")
        print("3. Modifier un livre")
        print("4. Supprimer un livre")
        print("5. Rechercher un livre")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            titre = input("Titre : ")
            isbn = input("ISBN : ")
            annee = saisir_entier("Année de publication : ")
            nombre = saisir_entier("Nombre d'exemplaires : ")
            id_categorie = saisir_entier("ID catégorie : ")
            livre = Livre(None, titre, isbn, annee,nombre, id_categorie)
            livre.ajouter()

        elif choix == "2":
            Livre.afficher()

        elif choix == "3":
            id_livre = saisir_entier("ID livre : ")
            titre = input("Titre : ")
            isbn = input("ISBN : ")
            annee = saisir_entier("Année : ")
            nombre = saisir_entier("Nombre d'exemplaires : ")
            id_categorie = saisir_entier("ID catégorie : ")
            livre = Livre(
                id_livre, titre, isbn, annee,
                nombre, id_categorie
            )
            livre.modifier()

        elif choix == "4":
            id_livre = saisir_entier("ID livre à supprimer : ")
            Livre.supprimer(id_livre)

        elif choix == "5":
            mot_cle = input("Saisir le titre ou ISBN à rechercher : ")
            Livre.rechercher(mot_cle)

        elif choix == "0":
            break

        else:
            print("Choix invalide !")

# Gestion des lecteurs
def menu_lecteur():
    while True:
        print("\n===== GESTION DES LECTEURS =====")
        print("1. Ajouter un lecteur")
        print("2. Afficher les lecteurs")
        print("3. Modifier un lecteur")
        print("4. Supprimer un lecteur")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            email = input("Email : ")
            telephone = input("Téléphone : ")
            date_inscription = input("Date d'inscription (AAAA-MM-JJ) : ")

            lecteur = Lecteur(
                None, nom, prenom, email, telephone, date_inscription
        )
            lecteur.ajouter()

        elif choix == "2":
            Lecteur.afficher()

        elif choix == "3":
            id_lecteur = saisir_entier("ID lecteur : ")
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            email = input("Email : ")
            telephone = input("Téléphone : ")
            date_inscription = input("Date d'inscription (AAAA-MM-JJ) : ")

            lecteur = Lecteur(
                id_lecteur, nom, prenom, email, telephone, date_inscription
            )
            lecteur.modifier()
        elif choix == "4":
            id_lecteur = saisir_entier("ID lecteur : ")
            Lecteur.supprimer(id_lecteur)

        elif choix == "0":
            break

        else:
            print("Choix invalide !")


# Gestion des emprunts
def menu_emprunt():
    while True:
        print("\n===== GESTION DES EMPRUNTS =====")
        print("1. Ajouter un emprunt")
        print("2. Afficher les emprunts")
        print("3. Modifier un emprunt")
        print("4. Supprimer un emprunt")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            date_emprunt = input("Date emprunt (AAAA-MM-JJ) : ")
            date_prevue = input("Date retour prévue (AAAA-MM-JJ) : ")
            date_reelle = input("Date retour réelle (ou vide) : ")

            if date_reelle == "":
                date_reelle = None

            statut = input("Statut (En cours / Retourne / En retard) : ")
            id_livre = saisir_entier("ID livre : ")
            id_lecteur = saisir_entier("ID lecteur : ")

            emprunt = Emprunt(
                None, date_emprunt, date_prevue,
                date_reelle, statut, id_livre, id_lecteur
            )
            emprunt.ajouter()

        elif choix == "2":
            Emprunt.afficher()

        elif choix == "3":
            id_emprunt = saisir_entier("ID emprunt : ")
            date_emprunt = input("Date emprunt : ")
            date_prevue = input("Date retour prévue : ")
            date_reelle = input("Date retour réelle (ou vide) : ")

            if date_reelle == "":
                date_reelle = None

            statut = input("Nouveau statut : ")
            id_livre = saisir_entier("ID livre : ")
            id_lecteur = saisir_entier("ID lecteur : ")

            emprunt = Emprunt(
                id_emprunt, date_emprunt, date_prevue,
                date_reelle, statut, id_livre, id_lecteur
            )
            emprunt.modifier()

        elif choix == "4":
            id_emprunt = saisir_entier("ID emprunt : ")
            Emprunt.supprimer(id_emprunt)

        elif choix == "0":
            break

        else:
            print("Choix invalide !")

# Gestion des relations auteur-livre
def menu_ecrire():
    while True:
        print("\n===== GESTION DES RELATIONS AUTEUR-LIVRE =====")
        print("1. Ajouter une relation")
        print("2. Afficher les relations")
        print("3. Supprimer une relation")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":
            id_auteur = saisir_entier("ID auteur : ")
            id_livre = saisir_entier("ID livre : ")

            relation = Ecrire(id_auteur, id_livre)
            relation.ajouter()

        elif choix == "2":
            Ecrire.afficher()

        elif choix == "3":
            id_auteur = saisir_entier("ID auteur : ")
            id_livre = saisir_entier("ID livre : ")

            relation = Ecrire(id_auteur, id_livre)
            relation.supprimer()

        elif choix == "0":
            break

        else:
            print("Choix invalide !")


# Gestion des statistiques
def menu_statistiques():
    print("\n===== GESTION DES STATISTIQUES =====")
    Statistiques.afficher()

# Menu principal
def main():
    while True:
        print("\n========================================")
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("========================================")
        print("1. Gestion des auteurs")
        print("2. Gestion des catégories")
        print("3. Gestion des livres")
        print("4. Gestion des lecteurs")
        print("5. Gestion des emprunts")
        print("6. Gestion des relations Auteur-Livre")
        print("7. Gestion des statistiques")
        print("0. Quitter")
        print("========================================")

        choix = input("Votre choix : ")

        if choix == "1":
            menu_auteur()

        elif choix == "2":
            menu_categorie()

        elif choix == "3":
            menu_livre()

        elif choix == "4":
            menu_lecteur()

        elif choix == "5":
            menu_emprunt()

        elif choix == "6":
            menu_ecrire()

        elif choix == "7":
            menu_statistiques()

        elif choix == "0":
            print("\nMerci d'avoir utilisé Library Management System !")
            print("Au revoir !")
            break

        else:
            print("Choix invalide !")

if __name__ == "__main__":
    main()