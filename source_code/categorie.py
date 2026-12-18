from source_code.connection import connecte_db

class Categorie:
    def __init__(self, id_categorie, nom_categorie, description):
        self.id_categorie = id_categorie
        self.nom_categorie = nom_categorie
        self.description = description

# Ajouter une catégorie
    def ajouter(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                INSERT INTO categorie (nom_categorie, description)
                VALUES (%s, %s)
            """
            valeurs = (self.nom_categorie, self.description)
            cursor.execute(sql, valeurs)
            db.commit()
            print("Catégorie ajoutée avec succès !")
            cursor.close()
            db.close()

# Afficher toutes les catégories
    @staticmethod
    def afficher():
        db = connecte_db()
        if db:
            cursor = db.cursor()
            cursor.execute("SELECT * FROM categorie")
            categories = cursor.fetchall()
            for categorie in categories:
                print(categorie)
            cursor.close()
            db.close()

# Modifier une catégorie
    def modifier(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                UPDATE categorie
                SET nom_categorie = %s, description = %s
                WHERE id_categorie = %s
            """
            valeurs = (
                self.nom_categorie,
                self.description,
                self.id_categorie
            )
            cursor.execute(sql, valeurs)
            db.commit()
            print("Catégorie modifiée avec succès !")
            cursor.close()
            db.close()

 # Supprimer une catégorie
    @staticmethod
    def supprimer(id_categorie):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = "DELETE FROM categorie WHERE id_categorie = %s"
            cursor.execute(sql, (id_categorie,))
            db.commit()
            print("Catégorie supprimée avec succès !")
            cursor.close()
            db.close()
