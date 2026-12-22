from connection import connecte_db

class Livre:
    def __init__(self, id_livre, titre, isbn, annee_publication, nombre_exemplaires, id_categorie, nombre_disponible=None):
        self.id_livre = id_livre
        self.titre = titre
        self.isbn = isbn
        self.annee_publication = annee_publication
        self.nombre_exemplaires = nombre_exemplaires
        self.id_categorie = id_categorie
        if nombre_disponible is None:
            self.nombre_disponible = nombre_exemplaires
        else:
            self.nombre_disponible = nombre_disponible
            
 # Vérification des données
    def verifier_donnees(self):
        if not self.titre or not self.titre.strip():
            print("Erreur : le titre est obligatoire !")
            return False

        if not self.isbn or not str(self.isbn).strip():
            print("Erreur : ISBN obligatoire !")
            return False

        if not isinstance(self.annee_publication, int) or self.annee_publication <= 0:
            print("Erreur : année de publication invalide !")
            return False

        if not isinstance(self.nombre_exemplaires, int) or self.nombre_exemplaires < 0:
            print("Erreur : nombre d'exemplaires invalide !")
            return False

        if not isinstance(self.nombre_disponible, int):
            print("Erreur : nombre disponible invalide !")
            return False

        if not 0 <= self.nombre_disponible <= self.nombre_exemplaires:
            print("Erreur : nombre disponible invalide !")
            return False

        if not isinstance(self.id_categorie, int) or self.id_categorie <= 0:
            print("Erreur : catégorie invalide !")
            return False

        return True
    
# Ajouter un livre
    def ajouter(self):
        if self.nombre_exemplaires < 0:
            print("Erreur : nombre d'exemplaires invalide !")
            return
        if not 0 <= self.nombre_disponible <= self.nombre_exemplaires:
            print("Erreur : nombre disponible invalide !")
            return
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                INSERT INTO livre
                (titre, isbn, annee_publication, nombre_exemplaires, id_categorie, nombre_disponible)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            valeurs = (
                self.titre,
                self.isbn,
                self.annee_publication,
                self.nombre_exemplaires,
                self.id_categorie,
                self.nombre_disponible
            )
            cursor.execute(sql, valeurs)
            db.commit()
            print("Livre ajouté avec succès !")
            cursor.close()
            db.close()

# Afficher tous les livres
    @staticmethod
    def afficher():
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                SELECT livre.*, categorie.nom_categorie
                FROM livre
                INNER JOIN categorie
                ON livre.id_categorie = categorie.id_categorie
            """
            cursor.execute(sql)
            livres = cursor.fetchall()
            for livre in livres:
                print(livre)
            cursor.close()
            db.close()

# Modifier un livre
    def modifier(self):
        if self.nombre_exemplaires < 0:
            print("Erreur : nombre d'exemplaires invalide !")
            return
        db = connecte_db()
        if db:
            cursor = db.cursor()

            # Récupérer le nombre de livres déjà empruntés
            cursor.execute("""
                SELECT nombre_exemplaires - nombre_disponible
                FROM livre
                WHERE id_livre = %s
            """, (self.id_livre,))

            resultat = cursor.fetchone()

            if resultat is None:
                print("Livre introuvable !")
                cursor.close()
                db.close()
                return

            nombre_emprunte = resultat[0]

            if self.nombre_exemplaires < nombre_emprunte:
                print("Erreur : le nombre total est inférieur aux livres empruntés !")
                cursor.close()
                db.close()
                return

            self.nombre_disponible = self.nombre_exemplaires - nombre_emprunte

            sql = """
                UPDATE livre
                SET titre = %s,
                    isbn = %s,
                    annee_publication = %s,
                    nombre_exemplaires = %s,
                    id_categorie = %s,
                    nombre_disponible = %s
                WHERE id_livre = %s
            """
            valeurs = (
                self.titre,
                self.isbn,
                self.annee_publication,
                self.nombre_exemplaires,
                self.id_categorie,
                self.nombre_disponible,
                self.id_livre
            )

            cursor.execute(sql, valeurs)
            db.commit()
            print("Livre modifié avec succès !")
            cursor.close()
            db.close()
# Supprimer un livre
    @staticmethod
    def supprimer(id_livre):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            cursor.execute("""
                SELECT nombre_exemplaires - nombre_disponible
                FROM livre
                WHERE id_livre = %s
            """, (id_livre,))
            resultat = cursor.fetchone()
            if resultat is None:
                print("Livre introuvable !")
            elif resultat[0] > 0:
                print("Impossible : ce livre possède des emprunts en cours !")
            else:
                sql = "DELETE FROM livre WHERE id_livre = %s"
                cursor.execute(sql, (id_livre,))
                db.commit()
                print("Livre supprimé avec succès !")
            cursor.close()
            db.close()

# Rechercher un livre par titre ou ISBN
    @staticmethod
    def rechercher(mot_cle):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                SELECT *
                FROM livre
                WHERE titre LIKE %s OR isbn LIKE %s
            """
            valeur = (f"%{mot_cle}%", f"%{mot_cle}%")
            cursor.execute(sql, valeur)
            livres = cursor.fetchall()
            if livres:
                print("Résultat de la recherche :")
                for livre in livres:
                    print(livre)
            else:
                print("Aucun livre trouvé !")
            cursor.close()
            db.close()
