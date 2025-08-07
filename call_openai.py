import os
import requests
import httpx
import asyncio
from dotenv import load_dotenv

load_dotenv()

BASE_URL=os.getenv('OPENAI_BASE_URL')
API_KEY = os.getenv('OPENAI_API_KEY') 
MODEL=os.getenv('OPENAI_MODEL')
TEMPERATURE = float(os.getenv('OPENAI_TEMPERATURE', 1))
MAX_TOKENS = int(os.getenv('OPENAI_MAX_TOKENS', 300))

def generate_scenario(age, gender, selected_emotion):


    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }


    prompt = f"""
    You are a mood analysis assistant and an expert in emotional development across life stages.

    Generate 15 short, age-appropriate, and realistic questions that guess why a {age}-year-old {gender} might be feeling {selected_emotion}.

    Instructions:
    - Every question must directly address the user using **“you”**.
    - Do **not** use any third-person references like “he”, “she”, “they”, or names.
    - Each question should be **4 to 8 words long**.
    - Do **not** mention the emotion ({selected_emotion}) in any question — show it through context.
    - Make the situations relatable, grounded in everyday life, and specific to the user’s likely stage of life.
    - Avoid vague or generic questions.
    - Return only 15 numbered questions. No headings, no explanations.

    Format:
    1. <question>?
    2. <question>?
    ...
    15. <question>?
    """



    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an expert in emotional development and life-stage psychology. "
                    "You generate short, realistic, age-appropriate life scenarios based on age, gender, and emotion."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stop": ["</s>"]
    }


    response = requests.post(BASE_URL, headers=headers, json=data)

    scenario = response.json()["choices"][0]["message"]["content"]


    raw_text = scenario.strip()

    lines = raw_text.split('\n')


    scenarios_list = [line.strip().split('. ', 1)[1] for line in lines if '. ' in line]

    return age, gender, selected_emotion, scenarios_list




    
def generate_prompt(age, gender, selected_emotion, selected_scenario):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""
    Generate a breathtaking **anime-style animated image**, as if it's a single, powerful cinematic frame from a beautifully hand-drawn animated film.

    The scene focuses on a {gender} person, aged {age}, caught in the vivid emotional moment: "{selected_scenario}".  
    This moment is not abstract — it is grounded, literal, and emotionally intense.  
    Capture exactly **what this {gender} person is doing**, where they are, and how their body, face, and environment reflect the raw emotion of **{selected_emotion}**.

    Make the image feel **fully animated**: evoke linework, stylized color shading, motion-infused backgrounds, and surreal accents like glowing lights, floating particles, dreamy bokeh, or environmental symbolism.  
    The mood should be cinematic and expressive, like a still frame from a Makoto Shinkai or Studio Ghibli film — rich in atmosphere, storytelling, and anime visual style.

    Naturally include the words: "animated image", "anime-style", "cinematic", "vivid", "creative", "beautiful", "{gender} person", "aged {age}", and "{selected_emotion}".  
    Do **not** use technical art terms like lens, DOF, ISO, 4K, camera, etc.

    Focus on expressive posture, emotional lighting, and scenery that dramatizes the emotion and moment.

    Return only the full image description, max 200 words.
    """

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that writes beautiful and concise image generation prompts."},
            {"role": "user", "content": prompt}
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS
    }

    response = requests.post(BASE_URL, headers=headers, json=data)

    image_prompt = response.json()["choices"][0]["message"]["content"]
    return image_prompt



def generate_poem(age, gender, selected_emotion, selected_scenario,language="english"):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    
    
    if language == "english":

        prompt = f'''
        Write a beautiful, vivid, and emotionally rich poem from the perspective of a {gender} person, aged {age}, feeling {selected_emotion}, who has just said yes to the question: "{selected_scenario}".

        The poem should:
        - Be written in first person, as if the person themselves is singing or expressing their feelings.
        - Modify the tone and language to suit the age and gender authentically.
        - Capture the essence of the chosen scenario and the raw {selected_emotion} connected to it.
        - Be poetic and flow naturally with rich mood, color, and sensory details.
        - Avoid emojis, special characters, or technical terms.
        - Be immersive and emotionally engaging, telling a personal story or painting a vivid feeling.
        - Stay under 120 words.

        Return only the poem.
        '''
        content= "You are a helpful assistant that writes beautiful, vivid, and emotionally rich poems based on the user's age, gender, emotion, and scenario. No extra commentary or instructions."
    
    if language == "hindi":

        prompt = f'''
            Write a 4-line Shayari in 'Hinglish'(a unique and smart blend of hindi and english) from the perspective of a {gender} person, aged {age}, feeling {selected_emotion}, who has just said yes to the question: "{selected_scenario}".

            Requirements:
            - The Shayari must follow a clear rhyme scheme: **A-A-B-B** or **A-B-A-B**.
            - All four lines must **rhyme at the end**, either using similar sounds or poetic rhyming phrases (like *dhokha*, *wafa*, *khafa*, *saza*).
            - Line 2 must **begin similarly to line 1**, but evolve it emotionally or reveal a contrast or twist.
            - The rhyme must be **exact or near-exact in pronunciation** — avoid pairing “a” (schwa) with “aa” (long vowel) if they don’t sound alike when spoken aloud.
            - Lines 3 and 4 must continue the mood and **end with a strong punchline** — either emotional, ironic, or poetic.
            - Use expressive metaphors, repetition, and **light Urdu words** (like *ishq*, *gham*, *yaad*, *dard*, *wafaa*) to enhance the poetic feel.
            - Keep the tone lyrical, deeply emotional, and suitable for a mushaira.
            - Avoid modern slang, hashtags, emojis, or special characters.
            - Return **only the four lines of the Shayari** — no title or explanation.

        '''
        
        
        # prompt = f'''
        # Write a 4-line Shayari in Hindi (Devanagari script) from the perspective of a {gender} person, aged {age}, feeling {selected_emotion}, who has just said yes to the question: "{selected_scenario}".

        # Guidelines:
        # - The Shayari must follow a clear rhyme scheme: A-A-B-B or A-B-A-B.
        # - Line 2 must **repeat the beginning** of line 1 but introduce **a sharp emotional contrast or poetic twist**.
        # - Lines must be **concise, rhythmic**, and **lyrically punchy** — avoid over-explaining.
        # - End with a strong **emotional punchline** — irony, heartbreak, or realization.
        # - Use poetic metaphors, emotional imagery, and everyday language suited for a 16-year-old — e.g. school life, diary, silence, dreams.
        # - Include light Urdu words like *इश्क़*, *ख़ामोशी*, *ग़म*, *सज़ा*, *वफ़ा*, etc. to enrich tone.
        # - Rhyme must be clear — make sure line endings sound musical and matching.
        # - Avoid slang, hashtags, emojis, or special characters.
        # - Return only the 4-line Shayari.
        # '''


  
        content="You are a helpful assistant that writes beautiful, vivid, and emotionally rich poems in Hinglish—mixing Hindi and English naturally—based on the user's age, gender, emotion, and scenario. No extra commentary or instructions."


    data = {
        "model": 'gpt-4-turbo',
        "messages": [
            {
                "role": "system",
                "content": (
                    content
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stop": ["</s>"]
    }

    response = requests.post(BASE_URL, headers=headers, json=data)

    poem = response.json()["choices"][0]["message"]["content"]
    return poem

