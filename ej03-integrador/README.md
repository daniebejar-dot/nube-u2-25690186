# Ej. 03 - API del caso guía con FastAPI

## Objetivo
Desarrollar un servicio integrador con FastAPI que consulte información de clima, países y Supabase, y permita acceder a ella mediante una API.

## Cómo ejecutarlo
1. Abre una terminal en la carpeta del proyecto.
2. Instala las dependencias indicadas en `requirements.txt` (si aplica).
3. Configura las variables de entorno necesarias en un archivo `.env` local.
4. Ejecuta el servicio con el comando correspondiente al proyecto.

Ejemplo de ejecución local:
```bash
uvicorn main:app --reload
```

Documentación interactiva:
```text
http://localhost:8000/docs
```

> Ajusta los comandos anteriores a los nombres reales de los archivos y servicios de tu proyecto.

## Evidencia
Agrega en `capturas/` imágenes de:
- La documentación Swagger (`/docs`).
- Las pruebas de los endpoints.
- La integración con los servicios externos o Supabase.

Ejemplo:
```markdown
![Documentación Swagger](capturas/swagger.png)
```

## Resultados / mediciones
| prueba | tiempo | estado |
|---|---:|---|
| Consulta de clima | [medir] | [resultado] |
| Consulta de países | [medir] | [resultado] |
| Consulta o escritura en Supabase | [medir] | [resultado] |

## Reflexión
En esta práctica aprendí a integrar diferentes fuentes de información en una sola API utilizando FastAPI. También comprendí la importancia de organizar los endpoints y manejar correctamente las respuestas de los servicios externos. En producción agregaría validaciones, manejo de errores y protección de las credenciales mediante variables de entorno.
