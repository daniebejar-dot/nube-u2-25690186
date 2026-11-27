# Ej. 06 - Mensajería asíncrona con RabbitMQ

## Objetivo
Implementar una cola de inferencias asíncronas con RabbitMQ y workers para procesar tareas sin mantener al usuario esperando la respuesta del procesamiento.

## Cómo ejecutarlo
1. Abre una terminal en la carpeta del proyecto.
2. Inicia los servicios con Docker Compose:

```bash
docker compose up --build
```

3. Revisa el estado de los contenedores:

```bash
docker compose ps
```

4. Abre el panel de RabbitMQ, si está habilitado en el proyecto:

```text
http://localhost:15672
```

5. Envía una tarea al servicio que publica mensajes y verifica que un worker la procese.

> Completa los datos de acceso y los endpoints según tu configuración. No publiques contraseñas ni credenciales.

## Evidencia
Guarda en `capturas/`:
- RabbitMQ funcionando.
- La cola creada y los mensajes publicados.
- El worker procesando una tarea.
- La respuesta o resultado del procesamiento.

Ejemplo:
```markdown
![Panel de RabbitMQ](capturas/rabbitmq.png)
![Procesamiento del worker](capturas/worker.png)
```

## Resultados / mediciones
| prueba | tiempo | estado |
|---|---:|---|
| Publicación de tarea | [medir] | [resultado] |
| Consumo por worker | [medir] | [resultado] |
| Procesamiento de inferencia | [medir] | [resultado] |

## Reflexión
En esta práctica aprendí cómo RabbitMQ permite enviar tareas mediante colas para que los workers las procesen de forma asíncrona. Esto ayuda a desacoplar los servicios y evita que una solicitud tenga que esperar todo el procesamiento. En producción agregaría reintentos, manejo de mensajes fallidos y monitoreo de las colas.
