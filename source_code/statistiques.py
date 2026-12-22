from connection import connecte_db

class Statistiques:

    # Nombre total de livres
    @staticmethod
    def nombre_livres():
        return Statistiques.executer_requete(
            "SELECT COUNT(*) FROM livre"
        )

    # Nombre total de lecteurs
    @staticmethod
    def nombre_lecteurs():
        return Statistiques.executer_requete(
            "SELECT COUNT(*) FROM lecteur"
        )

    # Nombre total des emprunts
    @staticmethod
    def nombre_emprunts():
        return Statistiques.executer_requete(
            "SELECT COUNT(*) FROM emprunt"
        )

    # Nombre de livres disponibles
    @staticmethod
    def nombre_livres_disponibles():
        return Statistiques.executer_requete(
            "SELECT COALESCE(SUM(nombre_disponible), 0) FROM livre"
        )

    # Exécution des requêtes SQL
    @staticmethod
    def executer_requete(sql):
        db = None
        cursor = None

        try:
            db = connecte_db()
            if db is None:
                return None
            cursor = db.cursor()
            cursor.execute(sql)
            resultat = cursor.fetchone()
            return resultat[0] if resultat else 0
        except Exception as e:
            print("Erreur lors du calcul :", e)
            return None

        finally:
            if cursor is not None:
                cursor.close()
            if db is not None:
                db.close()

    # Afficher toutes les statistiques
    @staticmethod
    def afficher():
        print("\n===== STATISTIQUES DE LA BIBLIOTHEQUE =====")
        livres = Statistiques.nombre_livres()
        lecteurs = Statistiques.nombre_lecteurs()
        emprunts = Statistiques.nombre_emprunts()
        disponibles = Statistiques.nombre_livres_disponibles()

        if None in (livres, lecteurs, emprunts, disponibles):
            print("Impossible d'afficher toutes les statistiques.")
            return

        print("Nombre total de livres :", livres)
        print("Nombre total de lecteurs :", lecteurs)
        print("Nombre total des emprunts :", emprunts)
        print("Nombre de livres disponibles :", disponibles)

        print("===========================================\n")
