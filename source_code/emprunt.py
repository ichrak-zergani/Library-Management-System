
from connection import connecte_db

class Emprunt:
    def __init__(self, id_emprunt, date_emprunt,date_retour_prevue, date_retour_reelle, statut, id_livre, id_lecteur):
        self.id_emprunt = id_emprunt
        self.date_emprunt = date_emprunt
        self.date_retour_prevue = date_retour_prevue
        self.date_retour_reelle = date_retour_reelle
        self.statut = statut
        self.id_livre = id_livre
        self.id_lecteur = id_lecteur

# Ajouter un emprunt
    def ajouter(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            try:
                db.start_transaction()

                # Vérifier si le livre existe et est disponible
                cursor.execute("""
                    SELECT nombre_disponible
                    FROM livre
                    WHERE id_livre = %s
                    FOR UPDATE
                """, (self.id_livre,))
                resultat = cursor.fetchone()
                if resultat is None:
                    print("Livre introuvable !")
                    db.rollback()
                    return
                if resultat[0] <= 0:
                    print("Ce livre n'est pas disponible !")
                    db.rollback()
                    return
                
                # Vérifier si le lecteur existe
                cursor.execute("""
                    SELECT id_lecteur
                    FROM lecteur
                    WHERE id_lecteur = %s
                """, (self.id_lecteur,))
                if cursor.fetchone() is None:
                    print("Lecteur introuvable !")
                    db.rollback()
                    return
                
# Ajouter l'emprunt
                sql = """
                    INSERT INTO emprunt
                    (date_emprunt, date_retour_prevue,date_retour_reelle, statut, id_livre, id_lecteur)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                valeurs = (
                    self.date_emprunt,
                    self.date_retour_prevue,
                    self.date_retour_reelle,
                    self.statut,
                    self.id_livre,
                    self.id_lecteur
                )
                cursor.execute(sql, valeurs)

                # Diminuer le nombre de livres disponibles
                cursor.execute("""
                    UPDATE livre
                    SET nombre_disponible = nombre_disponible - 1
                    WHERE id_livre = %s
                """, (self.id_livre,))
                db.commit()
                print("Emprunt ajouté avec succès !")
            except Exception as e:
                db.rollback()
                print("Erreur :", e)
            finally:
                cursor.close()
                db.close()

# Afficher tous les emprunts
    @staticmethod
    def afficher():
        db = connecte_db()
        if db:
            cursor = db.cursor()
            sql = """
                SELECT emprunt.*,
                       livre.titre,
                       lecteur.nom,
                       lecteur.prenom
                FROM emprunt
                INNER JOIN livre
                ON emprunt.id_livre = livre.id_livre
                INNER JOIN lecteur
                ON emprunt.id_lecteur = lecteur.id_lecteur
            """
            cursor.execute(sql)
            emprunts = cursor.fetchall()
            for emprunt in emprunts:
                print(emprunt)
            cursor.close()
            db.close()

# Modifier un emprunt
    def modifier(self):
        db = connecte_db()
        if db:
            cursor = db.cursor()
            try:
                db.start_transaction()
                cursor.execute("""
                    SELECT statut, id_livre
                    FROM emprunt
                    WHERE id_emprunt = %s
                    FOR UPDATE
                """, (self.id_emprunt,))
                resultat = cursor.fetchone()
                if resultat is None:
                    print("Emprunt introuvable !")
                    db.rollback()
                    return
                ancien_statut, ancien_id_livre = resultat
                if self.statut not in ("En cours", "Retourne", "En retard"):
                    print("Statut invalide !")
                    db.rollback()
                    return

                # Empêcher le changement de livre
                if self.id_livre != ancien_id_livre:
                    print("Impossible de changer le livre d'un emprunt !")
                    db.rollback()
                    return

                # Passage vers Retourne
                if ancien_statut != "Retourne" and self.statut == "Retourne":

                    if self.date_retour_reelle is None:
                        print("Veuillez saisir la date de retour réelle !")
                        db.rollback()
                        return

                    cursor.execute("""
                        UPDATE livre
                        SET nombre_disponible = nombre_disponible + 1
                        WHERE id_livre = %s
                    """, (ancien_id_livre,))

                # Empêcher de rendre un livre déjà retourné
                elif ancien_statut == "Retourne" and self.statut != "Retourne":
                    print("Impossible : ce livre a déjà été retourné !")
                    db.rollback()
                    return

                sql = """
                    UPDATE emprunt
                    SET date_emprunt = %s,
                        date_retour_prevue = %s,
                        date_retour_reelle = %s,
                        statut = %s,
                        id_lecteur = %s
                    WHERE id_emprunt = %s
                """
                valeurs = (
                    self.date_emprunt,
                    self.date_retour_prevue,
                    self.date_retour_reelle,
                    self.statut,
                    self.id_lecteur,
                    self.id_emprunt
                )
                cursor.execute(sql, valeurs)
                db.commit()
                print("Emprunt modifié avec succès !")

            except Exception as e:
                db.rollback()
                print("Erreur :", e)

            finally:
                cursor.close()
                db.close()

# Supprimer un emprunt
    @staticmethod
    def supprimer(id_emprunt):
        db = connecte_db()
        if db:
            cursor = db.cursor()

            try:
                db.start_transaction()
                cursor.execute("""
                    SELECT id_livre, statut
                    FROM emprunt
                    WHERE id_emprunt = %s
                    FOR UPDATE
                """, (id_emprunt,))

                resultat = cursor.fetchone()

                if resultat is None:
                    print("Emprunt introuvable !")
                    db.rollback()
                    return

                id_livre, statut = resultat

                # Récupérer le livre si l'emprunt est encore actif
                if statut != "Retourne":
                    cursor.execute("""
                        UPDATE livre
                        SET nombre_disponible = nombre_disponible + 1
                        WHERE id_livre = %s
                    """, (id_livre,))

                cursor.execute("""
                    DELETE FROM emprunt
                    WHERE id_emprunt = %s
                """, (id_emprunt,))

                db.commit()
                print("Emprunt supprimé avec succès !")

            except Exception as e:
                db.rollback()
                print("Erreur :", e)

            finally:
                cursor.close()
                db.close()
        