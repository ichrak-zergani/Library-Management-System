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
        if db.is_connected():
            print("Connexion réussie !")
            return db
        
    except mysql.connector.Error as e:
        print("Erreur de connexion à la base de données :", e)
        return None

 