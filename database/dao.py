from database import DB_connect
from database.DB_connect import DBConnect
from dataclasses import dataclass
from database.stazione import Stazione
from database.tratta import Tratta

@dataclass()

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_stazioni():
        conn = DB_connect.DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT * FROM stazione
        """
        cursor.execute(query)
        result = []
        for row in cursor.fetchall():
            s = Stazione(**row)
            result.append(s)
        return result
    @staticmethod
    def read_tratte(anno):
        conn = DB_connect.DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            select id_stazione1, id_stazione2, count(*) as p
            FROM tratta
            WHERE anno <= %s
            GROUP BY id_stazione1, id_stazione2 
            """
        try:
            cursor.execute(query,(anno,))
            result = []
            for row in cursor.fetchall():
                result.append(row)
        finally:
            cursor.close()
            conn.close()

        return result
if __name__ == "__main__":
    anno = 1950
    for r in DAO.read_tratte(anno):
        print(r)


