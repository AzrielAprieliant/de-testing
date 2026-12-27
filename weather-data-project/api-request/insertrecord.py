from apirequest import mock_fetch_data, fetch_data
import psycopg2

#print(mock_fetch_data())

def connect_to_db():
    print("Connecting to Posgresql database...")
    try:
        conn = psycopg2.connect(
            host='db',
            port=5432,
            database='db',
            user='db_user',
            password='db_password'
        )
        return conn
    except psycopg2.Error as e:
        print(f"Failed connection {e}")
        raise

def create_table(conn):
    print("creating table if not exists...")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                id SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_description TEXT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT
            );
        """)
        conn.commit()
        print("Table was created")
    except psycopg2.Error as e:
        print(f"Failed to create table {e}")
        raise

def insert_data(conn, data):
    print("inserting data")
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO dev.raw_weather_data (
            city,
            temperature,
            weather_description,
            wind_speed,
            time,
            inserted_at,
            utc_offset
        ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        """,(
        location['name'],
        weather['temperature'],
        weather['weather_descriptions'][0],
        weather['wind_speed'],
        location['localtime'],
        location['utc_offset']
        ))
        conn.commit()
        print("Data inserted succesfully")
    except psycopg2.Error as e:
        print(f"failed to unload data {e}")
        raise

def main():
    try:
        #data = mock_fetch_data()
        data = fetch_data()
        conn = connect_to_db()
        create_table(conn)
        insert_data(conn, data)
    except Exception as e:
        print(f"error in process {e}")
        raise
    finally:
        if 'conn' in locals():
            conn.close()
            print("database connection closed")

if __name__ == "__main__":
    main()