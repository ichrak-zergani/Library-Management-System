# Cette fonction permet de connecter le programme Python à la base de données MySQL.

import mysql.connector

def connecte_db():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="library_management"
        )

        print("Connexion réussie !")
        return db

    except mysql.connector.Error as e:
        print("Erreur :", e)
        return None
connecte_db()