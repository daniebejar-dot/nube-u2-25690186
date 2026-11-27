# Ej. 05 - Separación de microservicios

## Objetivo
Separar las funciones de ventas e inteligencia artificial en microservicios independientes, comunicados mediante un API Gateway, y observar su comportamiento al realizar pruebas de carga.

## Cómo ejecutarlo
1. Abre una terminal en la carpeta del proyecto.
2. Verifica que Docker y Docker Compose estén disponibles.
3. Levanta los servicios:

```bash
docker compose up --build
```

4. Comprueba que los contenedores estén activos:

```bash
docker compose ps
```

5. Ejecuta las pruebas de carga con el script o herramienta utilizada en la práctica.

> Agrega los comandos reales de tus pruebas y las rutas disponibles en tu proyecto.

## Evidencia
Guarda en `capturas/`:
- Los contenedores en ejecución.
- Las solicitudes realizadas al API Gateway.
- Los resultados de carga con 1 réplica.
- Los resultados de carga con 3 réplicas.

Ejemplo:
```markdown
![Servicios activos](capturas/servicios-activos.png)
![Prueba con una réplica](capturas/carga-1-replica.png)
![Prueba con tres réplicas](capturas/carga-3-replicas.png)
```

## Resultados / mediciones
| configuración | solicitudes | tiempo promedio | estado |
|---|---:|---:|---|
| 1 réplica | [dato] | [dato] | [resultado] |
| 3 réplicas | [dato] | [dato] | [resultado] |

## Reflexión
En esta práctica aprendí a separar las responsabilidades de una aplicación en microservicios y a utilizar un API Gateway para centralizar el acceso. Las pruebas de carga permiten observar cómo cambia el rendimiento al aumentar las réplicas. En producción también configuraría monitoreo, límites de recursos y escalado automático.
