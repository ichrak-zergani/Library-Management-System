from connection import connecte_db

class Auteur:
    def __init__(self, id_auteur, nom, prenom, nationalite):
        self.id_auteur = id_auteur
        self.nom = nom
        self.prenom = prenom
        self.nationalite = nationalite

 # Ajouter un auteur
    def ajouter(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                INSERT INTO auteur (nom, prenom, nationalite)
                VALUES (%s, %s, %s)
            """
            valeurs = (self.nom, self.prenom, self.nationalite)
            cursor.execute(sql, valeurs)
            db.commit()
            print("Auteur ajouté avec succès !")
            cursor.close()
            db.close()

 # Afficher tous les auteurs
    @staticmethod
    def afficher():
        db = connecte_db()
        if db:
            cursor = db.cursor()
            cursor.execute("SELECT * FROM auteur")
            auteurs = cursor.fetchall()
            for auteur in auteurs:
                print(auteur)
            cursor.close()
            db.close()

# Modifier un auteur
    def modifier(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                UPDATE auteur
                SET nom = %s, prenom = %s, nationalite = %s
                WHERE id_auteur = %s
            """
            valeurs = (
                self.nom,
                self.prenom,
                self.nationalite,
                self.id_auteur
            )
            cursor.execute(sql, valeurs)
            db.commit()
            print("Auteur modifié avec succès !")
            cursor.close()
            db.close()

# Supprimer un auteur
    def supprimer(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = "DELETE FROM auteur WHERE id_auteur = %s"
            valeurs = (self.id_auteur,)
            cursor.execute(sql, valeurs)
            db.commit()
            if cursor.rowcount > 0:
                print("Auteur supprimé avec succès !")
            else:
                print("Auteur introuvable !")
            cursor.close()
            db.close()
