CREATE DATABASE battaglia_navale;

USE battaglia_navale;

CREATE TABLE partita (
    id_partita INT PRIMARY KEY,
    stato VARCHAR(20) NOT NULL
);

CREATE TABLE mossa (
    id_mossa INT AUTO_INCREMENT PRIMARY KEY,
    id_partita INT NOT NULL,
    riga INT NOT NULL,
    colonna INT NOT NULL,
    risultato VARCHAR(20) NOT NULL,

    FOREIGN KEY (id_partita)
        REFERENCES partita(id_partita)
);