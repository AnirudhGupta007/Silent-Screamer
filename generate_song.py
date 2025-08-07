import psycopg2
from sentence_transformers import SentenceTransformer
import random
import os
from dotenv import load_dotenv


load_dotenv()

db_name = os.getenv("temp_DB_NAME")
user = os.getenv("temp_USER")
password = os.getenv("temp_DB_PASS")
host = os.getenv("temp_HOST")
port = int(os.getenv("temp_PORT"))
embedding_model = os.getenv("EMBEDDING_MODEL")

model = SentenceTransformer(embedding_model)

HUME_TO_DB_EMOTION = {
    "Admiration": "Loved",
    "Adoration": "Loved",
    "Aesthetic Appreciation": "Happy",
    "Amusement": "Happy",
    "Anger": "Angry",
    "Anxiety": "Anxious",
    "Awe": "Excited",
    "Awkwardness": "Confused",
    "Boredom": "Lonely",
    "Calmness": "Loved",
    "Concentration": "Confused",
    "Confusion": "Confused",
    "Contemplation": "Confused",
    "Contempt": "Angry",
    "Contentment": "Happy",
    "Craving": "Lonely",
    "Desire": "Loved",
    "Determination": "Excited",
    "Disappointment": "Sad",
    "Disgust": "Angry",
    "Distress": "Overwhelmed",
    "Doubt": "Confused",
    "Ecstasy": "Excited",
    "Embarrassment": "Anxious",
    "Empathic Pain": "Sad",
    "Entrancement": "Excited",
    "Envy": "Lonely",
    "Excitement": "Excited",
    "Fear": "Scared",
    "Guilt": "Sad",
    "Horror": "Scared",
    "Interest": "Excited",
    "Joy": "Happy",
    "Love": "Loved",
    "Nostalgia": "Loved",
    "Pain": "Sad",
    "Pride": "Happy",
    "Realization": "Overwhelmed",
    "Relief": "Happy",
    "Romance": "Loved",
    "Sadness": "Sad",
    "Satisfaction": "Happy",
    "Shame": "Sad",
    "Surprise (negative)": "Anxious",
    "Surprise (positive)": "Excited",
    "Sympathy": "Loved",
    "Tiredness": "Exhausted",
    "Triumph": "Excited"
}


def search_similars(scenario, emotion):

    mapped_emotion = HUME_TO_DB_EMOTION.get(emotion, emotion)

    query_embedding = model.encode(scenario).tolist()

    conn = psycopg2.connect(
        dbname=db_name,
        user=user,
        password=password,
        host=host,
        port=port
    )
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            descriptive_text, age_range, gender, emotion, language,
            song_name1, song_name2, song_name3, song_name4, song_name5, song_name6,
            song_name7, song_name8
        FROM music_table
        WHERE LOWER(emotion) = LOWER(%s)
        ORDER BY embedding <=> %s::vector
        LIMIT 1;
    """, (mapped_emotion, query_embedding))

    result = cur.fetchone()
    cur.close()
    conn.close()

    if result:

        song_names = [name for name in result[5:] if name is not None]
        if song_names:
            return random.choice(song_names)
        else:
            print("⚠️ No song names available in the matched row.")
            return None
    else:
        print("❌ No matching entry found in database.")
        return None
