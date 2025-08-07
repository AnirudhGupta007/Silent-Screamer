import psycopg2
from sentence_transformers import SentenceTransformer
import pandas as pd
import psycopg2
import pandas as pd
import ast
import os
from dotenv import load_dotenv

load_dotenv()

db_name = os.getenv("temp_DB_NAME")
user = os.getenv("temp_USER")
password = os.getenv("temp_DB_PASS")
host = os.getenv("temp_HOST")
port = int(os.getenv("temp_PORT"))



def create_RAG():

    conn = psycopg2.connect(
            dbname=db_name,
            user=user,
            password=password,
            host=host,
            port=port
        )


    create_table_query = """
    CREATE TABLE IF NOT EXISTS music_table (
        id SERIAL PRIMARY KEY,
        age_range TEXT,
        gender TEXT,
        emotion TEXT,
        Descriptive_Text TEXT NOT NULL,
        language TEXT,
        song_name1 TEXT,
        song_name2 TEXT,
        song_name3 TEXT,
        song_name4 TEXT,
        song_name5 TEXT,
        song_name6 TEXT,
        song_name7 TEXT,
        song_name8 TEXT,
        embedding VECTOR(384)
    );
    """
    

    conn.autocommit = True
    cur = conn.cursor()

    cur.execute(create_table_query)
    conn.commit()

    model = SentenceTransformer("all-MiniLM-L6-v2")  

    df = pd.read_excel('rag_data/scenarios_with_music_prompts_Sorted.xlsx')
    
   

    df["embedding"] = df["Descriptive_Text"].apply(lambda x: model.encode(x).tolist())

  
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")


    for _, row in df.iterrows():
            embedding = row['embedding']
            scenario = row['Descriptive_Text']
            age_range=row['Age Range']
            gender=row['Gender']
            emotion=row['Emotion']
            language = 'English'
            cur.execute(
                """
                INSERT INTO music_table (age_range,gender,emotion,Descriptive_Text,embedding, language)
                VALUES (%s, %s, %s, %s, %s, %s);
                """,
                (age_range,gender,emotion,scenario,embedding, language)
            )

    conn.commit()
    cur.close()
    conn.close()


    def execute_one_time():

        def update_song_names(folder_path):
            conn = psycopg2.connect(
                    dbname="music_db",
                    user="rag_user",
                    password="itm@2016",
                    host="localhost",
                    port="5432"
                )
            cur = conn.cursor()

         
            files = [f for f in os.listdir(folder_path) if f.endswith(".mp3")]
            grouped = {}

            for file in files:
                key = file.split("_")[0] 
                grouped.setdefault(key, []).append(file)

            grouped = dict(sorted(grouped.items(), key=lambda x: float(x[0])))

            for row_id, base in enumerate(range(1, 11), start=1): 
                part1 = grouped.get(f"{base}.1", [])
                part2 = grouped.get(f"{base}.2", [])
                all_parts = sorted(part1 + part2) 

                if len(all_parts) != 8:
                    print(f" Skipping row {row_id}: Expected 8 parts, found {len(all_parts)}")
                    continue

                update_query = """
                UPDATE music_table
                SET
                    song_name1 = %s,
                    song_name2 = %s,
                    song_name3 = %s,
                    song_name4 = %s,
                    song_name5 = %s,
                    song_name6 = %s,
                    song_name7 = %s,
                    song_name8 = %s
                WHERE id = %s;
                """
                cur.execute(update_query, (*all_parts, row_id))
                

            conn.commit()
            cur.close()
            conn.close()



        

        import psycopg2

        def fill_missing_song_names_with_dummy_values():
            conn = psycopg2.connect(
                    dbname=db_name,
                    user=user,
                    password=password,
                    host=host,
                    port=port
                )
            cur = conn.cursor()

            cur.execute("""
                SELECT song_name1, song_name2, song_name3, song_name4,
                    song_name5, song_name6, song_name7, song_name8
                FROM music_table
                WHERE song_name1 IS NOT NULL AND song_name8 IS NOT NULL
            """)
            filled_rows = cur.fetchall()

            if not filled_rows:
                print(" No fully filled song name rows found.")
                return

         
            cur.execute("""
                SELECT id
                FROM music_table
                WHERE song_name1 IS NULL OR song_name2 IS NULL OR song_name3 IS NULL OR song_name4 IS NULL
                OR song_name5 IS NULL OR song_name6 IS NULL OR song_name7 IS NULL OR song_name8 IS NULL
                ORDER BY id
            """)
            rows_to_update = cur.fetchall()

            if not rows_to_update:
                print("No rows with missing song names. Nothing to update.")
                return




            for i, (row_id,) in enumerate(rows_to_update):
                dummy_values = filled_rows[i % len(filled_rows)]

                update_query = """
                UPDATE music_table
                SET
                    song_name1 = %s,
                    song_name2 = %s,
                    song_name3 = %s,
                    song_name4 = %s,
                    song_name5 = %s,
                    song_name6 = %s,
                    song_name7 = %s,
                    song_name8 = %s
                WHERE id = %s;
                """
                cur.execute(update_query, (*dummy_values, row_id))


            conn.commit()
            cur.close()
            conn.close()


        update_song_names("Generated_Songs")
        fill_missing_song_names_with_dummy_values()
    execute_one_time()
