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
  <img src="cahier_de_charge/MCD.drawio.png" alt="Modèle Conceptuel de Données (MCD)" width="85%">
</p>

  ### 2. Modèle Logique de Données (MLD)
  <p align="center">
  <img src="cahier_de_charge/MLD.drawio.png" alt="Modèle Conceptuel de Données (MCD)" width="85%">
</p>

