import psycopg

host="localhost"
port="5432"
user="postgres"
password="root"

with psycopg.connect(
    f"host={host} "
    f"port={port} "
    f"user={user} "
    f"password={password} dbname=postgres") as conn:
    conn.autocommit = True
    with conn.cursor() as cursor:
        cursor.execute("CREATE DATABASE kino_online_db WITH ENCODING 'UTF8';")
        print("Successfully created database 'kino_online_db'")

with psycopg.connect(
    f"host={host} "
    f"port={port} "
    f"user={user} "
    f"password={password} dbname=kino_online_db") as conn:
    conn.autocommit = True
    with conn.cursor() as cursor:
        #Запит
        cursor.execute("""CREATE TABLE films(
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            genres VARCHAR(50) NOT NULL,
            year INT2 NOT NULL,
            description TEXT
            );""")
        print("Successfully created table 'films'")

with psycopg.connect(
    f"host={host} "
    f"port={port} "
    f"user={user} "
    f"password={password} dbname=kino_online_db") as conn:
    conn.autocommit = True
    with conn.cursor() as cursor:
        #Запит
        cursor.execute("""INSERT INTO films(name, 
	            genres, 
	            year,
	            description) values('Блэйд',
	            'Боевик',
                '1998',
                'боевик 1998 года с элементами фильма ужасов'
                ); INSERT INTO films(name, 
	            genres, 
	            year,
	            description) values('Матрица',
	            'Научно-фантастический боевик',
                '1999',
                'Научно-фантастический боевик, поставленный братьями Вачовски по собственному сценарию'
                );
                """)
        print("Data inserted successfully")