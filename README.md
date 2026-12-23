# Library-Management-System
A library management system developed to streamline library operations, manage books and readers, and efficiently track borrowing and return activities.
## 📋Cahier des Charges – Library Management System

### 1. Présentation du Projet

   Library Management System est une application destinée à faciliter la gestion d'une bibliothèque, notamment les livres, les lecteurs et les opérations d'emprunt et de retour.
### 2. Objectifs Principaux

 - Organiser et gérer les livres.
- Gérer les informations des lecteurs.
- Suivre les emprunts et les retours.
- Faciliter la recherche des livres.
- Améliorer la gestion de la bibliothèque.
### 3. Besoins Fonctionnels

- Ajouter, modifier, supprimer et rechercher des livres.
- Gérer les lecteurs.
- Enregistrer les emprunts et les retours.
- Gérer les catégories et les auteurs.
- Consulter les statistiques des emprunts.
### 4. Les Données à 

- Livre : titre, ISBN, année de publication, nombre d'exemplaires.
- Auteur : nom, prénom, nationalité.
- Catégorie : nom et description.
- Lecteur : nom, prénom, email, téléphone.
- Emprunt : date d'emprunt, date de retour prévue et statut.
### 5. Règles de Gestion

- Chaque livre appartient à une seule catégorie.
- Un livre peut avoir un ou plusieurs auteurs.
- Un lecteur peut effectuer plusieurs emprunts.
### 6. Environnement Technique & Contraintes

**Stack technique :** MySQL, XAMPP, SQL, Python et VS Code.

**Contraintes techniques :** Respect des clés primaires et étrangères, de l'intégrité référentielle et de la normalisation des données. Utilisation de la POO avec Python et de Git/GitHub pour le suivi du projet.
### 7. Résultats Attendus

Le projet vise à développer une application simple et efficace permettant de gérer les livres, les lecteurs et les opérations d'emprunt et de retour. Il permettra d'améliorer l'organisation de la bibliothèque, de faciliter la recherche des livres et d'assurer un suivi fiable des informations et des activités.
- Chaque emprunt concerne un seul lecteur et un seul livre.
- Un livre ne peut être emprunté que si un exemplaire est disponible.
- Chaque emprunt doit avoir une date de retour prévue.

- > 📥 **[Télécharger le Cahier des Charges original](cahier_de_charge/LIBERARY.docx)**
  
  --
  ## 🗄️ Conception de la Base de Données

  ### 1. Modèle Conceptuel de Données (MCD)
  <p align="center">
  <img src="cahier_de_charge/Diagramme MCD.drawio.png" alt="Modèle Conceptuel de Données (MCD)" width="85%">
</p>

  ### 2. Modèle Logique de Données (MLD)
  <p align="center">
  <img src="cahier_de_charge/Diagramme MLD.drawio.png" alt="Modèle Conceptuel de Données (MCD)" width="85%">
</p>

----
# Cahier des Charges Techniques (CDCT)
## Library Management System

### 1. Architecture Technique

L'application Library Management System sera développée en Python avec une base de données MySQL. Elle permettra de gérer les livres, les auteurs, les catégories, les lecteurs ainsi que les opérations d'emprunt et de retour.

### 2. Technologies et Outils Utilisés

| Technologie | Utilisation |
|---|---|
| Python | Développement de la logique de l'application |
| MySQL | Stockage et gestion des données |
| SQL | Création et manipulation des données |
| XAMPP | Gestion de l'environnement serveur local |
| VS Code | Environnement de développement |
| Git | Gestion des versions du code |
| GitHub | Hébergement du projet et collaboration |

### 3. Organisation et Développement

Le développement sera basé sur la Programmation Orientée Objet (POO) afin d'assurer une meilleure organisation et réutilisation du code.

Les principales classes seront :
- Livre
- Auteur
- Categorie
- Lecteur
- Emprunt

Chaque classe contiendra les attributs et les méthodes nécessaires à la gestion de ses données.

### 4. Conception de la Base de Données

La base de données sera réalisée avec MySQL en suivant les modèles MCD et MLD établis.

Elle comprendra les principales entités suivantes :
- Livre
- Auteur
- Categorie
- Lecteur
- Emprunt

La structure devra respecter les relations définies dans le MCD et le MLD.

### 5. Connexion à la Base de Données

La connexion entre Python et MySQL sera assurée par la bibliothèque `mysql-connector-python`.

Cette connexion permettra à l'application d'exécuter des requêtes SQL pour consulter, ajouter, modifier et supprimer les données.

### 6. Fonctionnalités Techniques

L'application devra intégrer les opérations suivantes :

- Gestion des livres (CRUD).
- Gestion des auteurs et des catégories.
- Gestion des lecteurs.
- Enregistrement des emprunts et des retours.
- Vérification de la disponibilité des exemplaires.
- Recherche des livres.
- Consultation des statistiques des emprunts.

### 7. Contraintes Techniques et Sécurité

- Respect des clés primaires et étrangères.
- Respect de l'intégrité référentielle.
- Respect de la normalisation des données.
- Validation des informations saisies.
- Vérification de la disponibilité avant chaque emprunt.
- Gestion des erreurs lors des opérations sur la base de données.
- Protection des informations de connexion.

### 8. Gestion du Projet

Le projet sera organisé et suivi à l'aide de Git et GitHub.

Ces outils permettront :
- Le suivi des modifications.
- La sauvegarde des différentes versions.
- Le partage du code entre les membres de l'équipe.
- La collaboration durant le développement.

### 9. Tests et Validation

Des tests seront effectués pour vérifier :
- Le bon fonctionnement des opérations CRUD.
- La connexion entre Python et MySQL.
- La validité des données enregistrées.
- Le bon déroulement des emprunts et des retours.
- Le respect des règles de gestion.

### 10. Résultat Technique Attendu

Le résultat attendu est une application fonctionnelle, structurée et fiable, développée en Python et connectée à une base de données MySQL, permettant d'assurer une gestion efficace des activités d'une bibliothèque.
