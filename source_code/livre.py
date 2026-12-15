from connection import connecte_db

# Afficher la liste des livres 
def afficher_livres():
    db = connecte_db()
    if db:
        cursor = db.cursor()
        sql = "SELECT * FROM LIVRE"
        cursor.execute(sql)
        livres = cursor.fetchall()
        for livre in livres:
            print(livre)
        cursor.close()
        db.close()
afficher_livres()

# AJOUTER UN LIVRE
def ajouter_livre(titre, isbn, annee_publication,
                  nombre_exemplaires, id_categorie):
    db = connecte_db()
    if db:
        cursor = db.cursor()
        sql = """
        INSERT INTO LIVRE
        (titre, isbn, annee_publication,nombre_exemplaires, id_categorie)
         VALUES (%s, %s, %s, %s, %s)
        """
        valeurs = (
            titre, isbn, annee_publication,
            nombre_exemplaires, id_categorie
        )
        cursor.execute(sql, valeurs)
        db.commit()
        print("Livre ajouté avec succès !")
        cursor.close()
        db.close()