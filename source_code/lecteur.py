
from connection import connecte_db

class Lecteur:
    def __init__(self, id_lecteur, nom, prenom, email, telephone, date_inscription):
        self.id_lecteur = id_lecteur
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.telephone = telephone
        self.date_inscription = date_inscription

    # Ajouter un lecteur
    def ajouter(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                INSERT INTO lecteur
                (nom, prenom, email, telephone, date_inscription)
                VALUES (%s, %s, %s, %s, %s)
            """
            valeurs = (
                self.nom,
                self.prenom,
                self.email,
                self.telephone,
                self.date_inscription
            )
            cursor.execute(sql, valeurs)
            db.commit()
            print("Lecteur ajouté avec succès !")
            cursor.close()
            db.close()

    # Afficher tous les lecteurs
    @staticmethod
    def afficher():
        db = connecte_db()
        if db:
            cursor = db.cursor()
            cursor.execute("SELECT * FROM lecteur")
            lecteurs = cursor.fetchall()
            for lecteur in lecteurs:
                print(lecteur)
            cursor.close()
            db.close()

    # Modifier un lecteur
    def modifier(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                UPDATE lecteur
                SET nom = %s,
                    prenom = %s,
                    email = %s,
                    telephone = %s,
                    date_inscription = %s
                WHERE id_lecteur = %s
            """
            valeurs = (
                self.nom,
                self.prenom,
                self.email,
                self.telephone,
                self.date_inscription,
                self.id_lecteur
            )
            cursor.execute(sql, valeurs)
            db.commit()
            print("Lecteur modifié avec succès !")
            cursor.close()
            db.close()

    # Supprimer un lecteur
    @staticmethod
    def supprimer(id_lecteur):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = "DELETE FROM lecteur WHERE id_lecteur = %s"
            cursor.execute(sql, (id_lecteur,))
            db.commit()
            print("Lecteur supprimé avec succès !")
            cursor.close()
            db.close()
