
from fastapi import FastAPI
import requests
import os
from dotenv import load_dotenv
from supabase import create_client

# Cargar credenciales de Supabase
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI(
    title="Integrador de APIs",
    description="API que integra información de clima y países con Supabase",
    version="1.0.0"
)


# Guardar consultas en Supabase sin detener la API si falla
def guardar_consulta(tipo, consulta, resultado):
    try:
        supabase.table("consultas").insert({
            "tipo": tipo,
            "consulta": consulta,
            "resultado": resultado
        }).execute()
    except Exception as error:
        print("Error al guardar en Supabase:", error)


@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a mi integrador de APIs",
        "estado": "Funcionando correctamente"
    }


# Consultar clima
@app.get("/clima/{ciudad}")
def obtener_clima(ciudad: str):
    url = f"https://wttr.in/{ciudad}?format=j1"
    respuesta = requests.get(url, timeout=15)

    if respuesta.status_code != 200:
        return {"error": "No se pudo obtener el clima"}

    datos = respuesta.json()
    actual = datos["current_condition"][0]

    resultado = {
        "ciudad": ciudad,
        "temperatura_celsius": actual["temp_C"],
        "sensacion_termica": actual["FeelsLikeC"],
        "humedad": actual["humidity"],
        "descripcion": actual["weatherDesc"][0]["value"]
    }

    guardar_consulta("clima", ciudad, resultado)

    return resultado


# Consultar información de países
@app.get("/pais/{nombre}")
def obtener_pais(nombre: str):
    url = f"https://restcountries.com/v3.1/name/{nombre}"
    respuesta = requests.get(url, timeout=15)

    if respuesta.status_code != 200:
        return {"error": "No se encontró el país"}

    pais = respuesta.json()[0]

    resultado = {
        "nombre": pais["name"]["common"],
        "capital": pais.get("capital", ["No disponible"])[0],
        "region": pais.get("region"),
        "poblacion": pais.get("population"),
        "continente": pais.get("continents", ["No disponible"])[0]
    }

    guardar_consulta("pais", nombre, resultado)

    return resultado
