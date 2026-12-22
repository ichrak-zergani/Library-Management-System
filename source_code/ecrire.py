from connection import connecte_db

class Ecrire:
    def __init__(self, id_auteur, id_livre):
        self.id_auteur = id_auteur
        self.id_livre = id_livre

# Ajouter une relation entre un auteur et un livre
    def ajouter(self):
        db = connecte_db()
        cursor = db.cursor()
        try:
            cursor.execute("""
                INSERT INTO ecrire (id_auteur, id_livre)
                VALUES (%s, %s)
            """, (self.id_auteur, self.id_livre))
            db.commit()
            print("Relation ajoutée avec succès !")
        except Exception as e:
            db.rollback()
            print("Erreur :", e)
        finally:
            cursor.close()
            db.close()

    # Afficher les relations auteur-livre
    @staticmethod
    def afficher():
        db = connecte_db()
        cursor = db.cursor()
        try:
            cursor.execute("""
                SELECT * FROM ecrire
            """)
            resultats = cursor.fetchall()
            for ligne in resultats:
                print(ligne)
        except Exception as e:
            print("Erreur :", e)
        finally:
            cursor.close()
            db.close()

    # Supprimer une relation
    def supprimer(self):
        db = connecte_db()
        cursor = db.cursor()
        try:
            cursor.execute("""
                DELETE FROM ecrire
                WHERE id_auteur = %s AND id_livre = %s
            """, (self.id_auteur, self.id_livre))
            db.commit()
            if cursor.rowcount > 0:
                print("Relation supprimée avec succès !")
            else:
                print("Relation introuvable.")
        except Exception as e:
            db.rollback()
            print("Erreur :", e)
        finally:
            cursor.close()
            db.close()