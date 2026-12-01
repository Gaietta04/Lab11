from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        if conn is None:
            return None
        result = []
        cursor = conn.cursor(dictionary=True)
        query = "SELECT id, nome, localita, altitudine, binari, attiva FROM stazione"
        cursor.execute(query)
        for row in cursor:
            result.append(Stazione(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte_fino_anno(year):
        conn = DBConnect.get_connection()
        if conn is None:
            return None
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, id_stazione1, id_stazione2, distanza, tipo, durata, anno
                       FROM tratta
                       WHERE anno <= %s"""
        cursor.execute(query, (year,))
        for row in cursor:
            result.append(Tratta(**row))
        cursor.close()
        conn.close()
        return result


