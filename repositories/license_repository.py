from clients.trino_client import get_trino_connection

class LicenseRepository:

    @staticmethod 
    def fetch_paginated_data(limit, offset):
        try:
            conn=get_trino_connection()
            cursor=conn.cursor()
            query="""SELECT Client_ID, CPU_CORES, Created_At, Expiry_At FROM License ORDER BY Created_At DESC LIMIT ? OFFSET ?"""
            cursor.execute(query, (limit, offset))
            rows=cursor.fetchall()
            columns=[col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
        
        except Exception as e:
            return str(e)

    @staticmethod 
    def count_all():
        try:
            conn=get_trino_connection()
            cursor=conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM License")
            return cursor.fetchone()[0] 
        
        except Exception as e:
            return str(e)

    @staticmethod
    def update_license(license_id, cpu_cores, expiry_at):
        try:
            conn=get_trino_connection()
            cursor=conn.cursor()

            query="""UPDATE License SET cpu_cores=?, expiry_at=? WHERE id=?"""
            cursor.execute(query, (cpu_cores, expiry_at, license_id))

        except Exception as e:
            return str(e)

    @staticmethod
    def delete_license(license_id):
        try:
            conn=get_trino_connection()
            cursor=conn.cursor()

            query="""DELETE FROM License WHERE id=?"""
            cursor.execute(query, (license_id)) 

        except Exception as e:
            return str(e)
        