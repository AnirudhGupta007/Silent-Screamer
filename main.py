from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import Optional

from api_status import get_api_account_status,get_last_generation_info
from leonardo_api import generate_image
from call_openai import generate_scenario, generate_prompt, generate_poem
from create_rag_pgdb import create_RAG
from manage_db import run_query
from generate_song import search_similars

from call_hume import get_audio_emotions
from fastapi.responses import JSONResponse


app = FastAPI()

class UserInfo(BaseModel):
    age :int
    gender: str
    emotion: str

class generation(BaseModel):
    age:int
    gender:str
    emotion:str
    scenario: str

class generation_language(BaseModel):
    age: int
    gender: str
    emotion: str
    scenario: str
    language: Optional[str] = "english" 

class gensong(BaseModel):
    scenario: str
    emotion: str

class db(BaseModel):
    query: str
    
class AudioRequest(BaseModel):
    file_name:str


app = FastAPI()
#Root route and redirection to /docs
@app.get("/", include_in_schema=False)
def redirect_to_docs():
    return RedirectResponse(url="/docs")



@app.post("/analyzeaudio")
async def analyze_audio(data: AudioRequest):
    try:
        emotions = await get_audio_emotions(data.file_name)
        return emotions
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"status_code": 500, "error": str(e)}
        )

    
@app.post("/generatescenarios")
def generate_scenario_api(data: UserInfo):
    age, gender, emotion = data.age, data.gender, data.emotion
    age, gender, emotion, scenario = generate_scenario(age, gender, emotion)    
    return {
        "scenario_list": scenario
        
    }


@app.post("/generatepoem")
def generate_poem_only(data: generation_language):
    age = data.age
    gender = data.gender
    emotion = data.emotion
    scenario = data.scenario
    language=data.language.lower()

    poem = generate_poem(age, gender, emotion, scenario,language)
    return {
        "poem": poem
    }

@app.post("/generateimage")
def generate_image_only(data: generation):
    age = data.age
    gender = data.gender
    emotion = data.emotion
    scenario = data.scenario

    prompt = generate_prompt(age, gender, emotion, scenario)
    image_result = generate_image(prompt)

    if image_result["status"] != "success":
        return JSONResponse(
            status_code=image_result.get("status_code", 504),
            content={
               
                "error": image_result.get("error", "TimeoutError"),
                "message": image_result.get("message", "Image generation failed."),

            }
        )

    return {
        "image_name": image_result["image_name"],
        "thumbnail_name": image_result["thumbnail_name"],
    }
    
@app.post("/generatesong")
def generate_song_only(data: gensong):
    scenario = data.scenario
    emotion = data.emotion
    song = search_similars(scenario,emotion)
    
    return {
        "song_name": song
    }


@app.post("/api/run_pg_query")
def modify_db(data: db):
    query=data.query
    query_status=run_query(query)
    return {
        "Query Status": query_status
        }

@app.get("/api/createrag")
def generate_rag():
    return create_RAG()


@app.get("/api/last_call_info")
def get_last_call_info():
    query_response=get_last_generation_info()
    return {
        "Query Status": query_response
        }


@app.get("/api/status")
def get_account_status():
    return get_api_account_status()



