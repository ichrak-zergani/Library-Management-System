-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1
-- Généré le : mar. 22 déc. 2026 à 23:19
-- Version du serveur : 10.4.32-MariaDB
-- Version de PHP : 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `library_management`
--

DELIMITER $$
--
-- Procédures
--
CREATE DEFINER=`root`@`localhost` PROCEDURE `ajouter_emprunt` (IN `p_id_livre` INT, IN `p_id_lecteur` INT, IN `p_date_emprunt` DATE, IN `p_date_retour_prevue` DATE)   BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    -- Vérifier le lecteur
    IF NOT EXISTS (
        SELECT 1 FROM lecteur
        WHERE id_lecteur = p_id_lecteur
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Lecteur introuvable';
    END IF;

    -- Diminuer le nombre de livres disponibles
    UPDATE livre
    SET nombre_disponible = nombre_disponible - 1
    WHERE id_livre = p_id_livre
    AND nombre_disponible > 0;

    IF ROW_COUNT() = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Livre indisponible ou introuvable';
    END IF;

    -- Ajouter l'emprunt
    INSERT INTO emprunt (
        date_emprunt,
        date_retour_prevue,
        date_retour_reelle,
        statut,
        id_livre,
        id_lecteur
    )
    VALUES (
        p_date_emprunt,
        p_date_retour_prevue,
        NULL,
        'En cours',
        p_id_livre,
        p_id_lecteur
    );

    COMMIT;
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `retourner_livre` (IN `p_id_emprunt` INT, IN `p_date_retour_reelle` DATE)   BEGIN
    DECLARE v_id_livre INT DEFAULT NULL;
    DECLARE v_statut VARCHAR(30);

    DECLARE CONTINUE HANDLER FOR NOT FOUND
        SET v_id_livre = NULL;

    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    SELECT id_livre, statut
    INTO v_id_livre, v_statut
    FROM emprunt
    WHERE id_emprunt = p_id_emprunt
    FOR UPDATE;

    IF v_id_livre IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Emprunt introuvable';
    END IF;

    IF v_statut = 'Retourne' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Livre deja retourne';
    END IF;

    UPDATE emprunt
    SET statut = 'Retourne',
        date_retour_reelle = p_date_retour_reelle
    WHERE id_emprunt = p_id_emprunt;

    UPDATE livre
    SET nombre_disponible = nombre_disponible + 1
    WHERE id_livre = v_id_livre;

    COMMIT;

END$$

--
-- Fonctions
--
CREATE DEFINER=`root`@`localhost` FUNCTION `nombre_emprunts_lecteur` (`p_id_lecteur` INT) RETURNS INT(11) DETERMINISTIC READS SQL DATA BEGIN
    DECLARE total INT;

    SELECT COUNT(*)
    INTO total
    FROM emprunt
    WHERE id_lecteur = p_id_lecteur;

    RETURN total;
END$$

CREATE DEFINER=`root`@`localhost` FUNCTION `nombre_livres_disponibles` () RETURNS INT(11) DETERMINISTIC READS SQL DATA BEGIN
    DECLARE total INT;

    SELECT COALESCE(SUM(nombre_disponible), 0)
    INTO total
    FROM livre;

    RETURN total;
END$$

DELIMITER ;

-- --------------------------------------------------------

--
-- Structure de la table `auteur`
--

CREATE TABLE `auteur` (
  `id_auteur` int(11) NOT NULL,
  `nom` varchar(100) NOT NULL,
  `prenom` varchar(100) NOT NULL,
  `nationalite` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `auteur`
--

INSERT INTO `auteur` (`id_auteur`, `nom`, `prenom`, `nationalite`) VALUES
(1, 'Martin', 'Paul', 'Francaise'),
(2, 'Alami', 'Youssef', 'Marocaine'),
(3, 'Brown', 'John', 'Americaine'),
(4, 'Haddad', 'Sara', 'Marocaine'),
(6, 'ana', 'hiya', 'canada');

-- --------------------------------------------------------

--
-- Structure de la table `categorie`
--

CREATE TABLE `categorie` (
  `id_categorie` int(11) NOT NULL,
  `nom_categorie` varchar(100) NOT NULL,
  `description` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `categorie`
--

INSERT INTO `categorie` (`id_categorie`, `nom_categorie`, `description`) VALUES
(1, 'Informatique', 'Livres sur informatique et programmation'),
(2, 'Roman', 'Romans litteraires'),
(3, 'Science', 'Livres scientifiques'),
(4, 'Histoire', 'Livres sur histoire');

-- --------------------------------------------------------

--
-- Structure de la table `ecrire`
--

CREATE TABLE `ecrire` (
  `id_auteur` int(11) NOT NULL,
  `id_livre` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `ecrire`
--

INSERT INTO `ecrire` (`id_auteur`, `id_livre`) VALUES
(1, 1),
(1, 4),
(2, 2),
(2, 6),
(3, 3),
(4, 5);

-- --------------------------------------------------------

--
-- Structure de la table `emprunt`
--

CREATE TABLE `emprunt` (
  `id_emprunt` int(11) NOT NULL,
  `date_emprunt` date NOT NULL,
  `date_retour_prevue` date NOT NULL,
  `date_retour_reelle` date DEFAULT NULL,
  `statut` varchar(30) NOT NULL,
  `id_livre` int(11) NOT NULL,
  `id_lecteur` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `emprunt`
--

INSERT INTO `emprunt` (`id_emprunt`, `date_emprunt`, `date_retour_prevue`, `date_retour_reelle`, `statut`, `id_livre`, `id_lecteur`) VALUES
(1, '2026-12-01', '2026-12-15', NULL, 'En cours', 1, 1),
(2, '2026-11-01', '2026-11-15', '2026-11-12', 'Retourne', 3, 2),
(3, '2026-12-05', '2026-12-20', NULL, 'En cours', 2, 3),
(4, '2026-10-01', '2026-10-15', '2026-10-18', 'En retard', 5, 4),
(5, '2026-12-10', '2026-12-24', NULL, 'En cours', 6, 1);

-- --------------------------------------------------------

--
-- Structure de la table `lecteur`
--

CREATE TABLE `lecteur` (
  `id_lecteur` int(11) NOT NULL,
  `nom` varchar(100) NOT NULL,
  `prenom` varchar(100) NOT NULL,
  `email` varchar(150) DEFAULT NULL,
  `telephone` varchar(20) DEFAULT NULL,
  `date_inscription` date DEFAULT curdate()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `lecteur`
--

INSERT INTO `lecteur` (`id_lecteur`, `nom`, `prenom`, `email`, `telephone`, `date_inscription`) VALUES
(1, 'Amrani', 'Salma', 'salma@example.com', '0600000001', '2026-01-10'),
(2, 'Bennani', 'Omar', 'omar@example.com', '0600000002', '2026-02-15'),
(3, 'Idrissi', 'Lina', 'lina@example.com', '0600000003', '2026-03-20'),
(4, 'Fassi', 'Adam', 'adam@example.com', '0600000004', '2026-04-05');

-- --------------------------------------------------------

--
-- Structure de la table `livre`
--

CREATE TABLE `livre` (
  `id_livre` int(11) NOT NULL,
  `titre` varchar(200) NOT NULL,
  `isbn` varchar(20) DEFAULT NULL,
  `annee_publication` int(11) DEFAULT NULL,
  `nombre_exemplaires` int(11) NOT NULL DEFAULT 0,
  `id_categorie` int(11) DEFAULT NULL,
  `nombre_disponible` int(11) NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `livre`
--

INSERT INTO `livre` (`id_livre`, `titre`, `isbn`, `annee_publication`, `nombre_exemplaires`, `id_categorie`, `nombre_disponible`) VALUES
(1, 'Python pour debutants', '9781111111111', 2023, 5, 1, 5),
(2, 'Apprendre SQL', '9782222222222', 2022, 3, 1, 3),
(3, 'Le Petit Prince', '9783333333333', 1943, 4, 2, 4),
(4, 'Les Miserables', '9784444444444', 1862, 2, 2, 2),
(5, 'La Science Moderne', '9785555555555', 2021, 6, 3, 6),
(6, 'Histoire du Maroc', '9786666666666', 2020, 3, 4, 3);

--
-- Index pour les tables déchargées
--

--
-- Index pour la table `auteur`
--
ALTER TABLE `auteur`
  ADD PRIMARY KEY (`id_auteur`);

--
-- Index pour la table `categorie`
--
ALTER TABLE `categorie`
  ADD PRIMARY KEY (`id_categorie`);

--
-- Index pour la table `ecrire`
--
ALTER TABLE `ecrire`
  ADD PRIMARY KEY (`id_auteur`,`id_livre`),
  ADD KEY `id_livre` (`id_livre`);

--
-- Index pour la table `emprunt`
--
ALTER TABLE `emprunt`
  ADD PRIMARY KEY (`id_emprunt`),
  ADD KEY `id_livre` (`id_livre`),
  ADD KEY `id_lecteur` (`id_lecteur`);

--
-- Index pour la table `lecteur`
--
ALTER TABLE `lecteur`
  ADD PRIMARY KEY (`id_lecteur`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Index pour la table `livre`
--
ALTER TABLE `livre`
  ADD PRIMARY KEY (`id_livre`),
  ADD UNIQUE KEY `isbn` (`isbn`),
  ADD KEY `id_categorie` (`id_categorie`);

--
-- AUTO_INCREMENT pour les tables déchargées
--

--
-- AUTO_INCREMENT pour la table `auteur`
--
ALTER TABLE `auteur`
  MODIFY `id_auteur` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT pour la table `categorie`
--
ALTER TABLE `categorie`
  MODIFY `id_categorie` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT pour la table `emprunt`
--
ALTER TABLE `emprunt`
  MODIFY `id_emprunt` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT pour la table `lecteur`
--
ALTER TABLE `lecteur`
  MODIFY `id_lecteur` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT pour la table `livre`
--
ALTER TABLE `livre`
  MODIFY `id_livre` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- Contraintes pour les tables déchargées
--

--
-- Contraintes pour la table `ecrire`
--
ALTER TABLE `ecrire`
  ADD CONSTRAINT `ecrire_ibfk_1` FOREIGN KEY (`id_auteur`) REFERENCES `auteur` (`id_auteur`),
  ADD CONSTRAINT `ecrire_ibfk_2` FOREIGN KEY (`id_livre`) REFERENCES `livre` (`id_livre`);

--
-- Contraintes pour la table `emprunt`
--
ALTER TABLE `emprunt`
  ADD CONSTRAINT `emprunt_ibfk_1` FOREIGN KEY (`id_livre`) REFERENCES `livre` (`id_livre`),
  ADD CONSTRAINT `emprunt_ibfk_2` FOREIGN KEY (`id_lecteur`) REFERENCES `lecteur` (`id_lecteur`);

--
-- Contraintes pour la table `livre`
--
ALTER TABLE `livre`
  ADD CONSTRAINT `livre_ibfk_1` FOREIGN KEY (`id_categorie`) REFERENCES `categorie` (`id_categorie`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
