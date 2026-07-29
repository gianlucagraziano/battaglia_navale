import mysql.connector

from pathlib import Path


def crea_connessione():

    connessione = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Casualstyle1900",
        database="battaglia_navale"
    )

    return connessione

def salva_partita(partita):

    connessione = crea_connessione()
    cursor = connessione.cursor()

    query = """
    INSERT INTO partita (id_partita, stato)
    VALUES (%s, %s)
    """

    valori = (
        partita.id_partita,
        partita.stato
    )

    cursor.execute(query, valori)

    connessione.commit()

    cursor.close()
    connessione.close()

    print("Partita salvata nel database")
    
    def aggiorna_partita(partita):

            connessione = crea_connessione()
            cursor = connessione.cursor()

            query = """
            UPDATE partita
            SET stato = %s
            WHERE id_partita = %s
            """

            valori = (
                partita.stato,
                partita.id_partita
            )

            cursor.execute(query, valori)

            connessione.commit()

            cursor.close()
            connessione.close()

            print("Partita aggiornata")
    
    def carica_mosse():

        percorso = Path(__file__).parent / "data" / "mosse.txt"

        connessione = crea_connessione()
        cursor = connessione.cursor()

        with open(percorso, "r", encoding="utf-8") as file:

            for riga_file in file:

                dati = riga_file.strip().split(";")

                id_partita = int(dati[0])
                riga = int(dati[1])
                colonna = int(dati[2])
                risultato = dati[3]

                query = """
                INSERT INTO mossa
                (id_partita, riga, colonna, risultato)
                VALUES (%s, %s, %s, %s)
                """

                valori = (
                    id_partita,
                    riga,
                    colonna,
                    risultato
                )

                cursor.execute(query, valori)

        connessione.commit()

        cursor.close()
        connessione.close()

        print("Mosse caricate nel database")