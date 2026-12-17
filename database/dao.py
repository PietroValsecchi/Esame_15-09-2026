from database.DB_connect import DBConnect
from model.airport import Airport

class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodi(valore):
        cnx = DBConnect.get_connection()
        result = []
        cursor=cnx.cursor()
        query = """SELECT a.STATE
                   FROM flights f, airports a
                   WHERE a.id = f.ORIGIN_AIRPORT_ID 
                   GROUP BY a.STATE 
                   HAVING COUNT(*) >= %s"""
        cursor.execute(query, (valore,))
        for row in cursor:
            result.append(row[0])
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_edges():
        cnx = DBConnect.get_connection()
        result = []
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT  a1.state as partenza, a2.state as arrivo, count(*) as peso
                   FROM flights f, airports a1, airports a2
                   WHERE a1.id = f.ORIGIN_AIRPORT_ID and a2.id = f.DESTINATION_AIRPORT_ID and a1.state<>a2.state 
                   GROUP BY a1.state, a2.state """
        cursor.execute(query)
        for row in cursor:
            result.append((row["partenza"], row["arrivo"], row["peso"]))
        cursor.close()
        cnx.close()
        return result

