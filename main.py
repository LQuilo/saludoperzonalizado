from fastapi import FastAPI
from datetime import datetime
from zoneinfo import ZoneInfo

ahora= datetime.now()
hora_actual= ahora.time()
app= FastAPI()


country_timezones ={
    "CO": "America/Bogota",
    "MX": "America/Mexico_city",
    "PE": "America/Lima",
    "AR": "America/Argentina/Buenos_Aires",
    "CL": "America/Santiago",
    "EC": "America/Guayaquill",
    "VE": "America/Caracas"
}

greetings = {
    "ES": "Hola",
    "EN": "Hello",
    "FR": "Bonjour",
    "PT": "Olá",
    "IT": "Ciao",
    "DE": "Hallo",
    "JP": "Konnichiwa",
    "CN": "Ni Hao",
    "RU": "Privet"
}

@app.get("/")
async def root():
    return {"message": "Hola Lenin"}

@app.get("/time/{iso_code}")
async def time (iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = ZoneInfo(timezone_str)
    return { "time": datetime.now(tz)}

@app.get("/greet/{name}/{language}")
async def greet(name: str, language: str):
     lang = language.upper()
     greeting = greetings.get(lang, "Hola")
     return {
        
        "message": f"{greeting}, {name}!"
    }