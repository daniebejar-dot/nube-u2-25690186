# Ej. 04 - Arquitectura de microservicios de TiendaIA

## Objetivo
Representar una arquitectura de microservicios para una tienda en línea y relacionar cada componente con el servicio equivalente de AWS.

## Descripción
El diagrama representa una propuesta de arquitectura en la nube para TiendaIA. Se deben identificar los componentes principales, sus responsabilidades y el servicio de AWS que podría cubrir cada función.

> Importante: esta actividad solicita una arquitectura de referencia de TiendaIA, no copiar el proyecto propio del equipo.

## Componentes y equivalentes de AWS
| componente o función | servicio equivalente de AWS | justificación |
|---|---|---|
| API Gateway | Amazon API Gateway | Recibe y distribuye las solicitudes |
| Servicios de aplicación | Amazon ECS o AWS Lambda | Ejecuta la lógica de los microservicios |
| Base de datos relacional | Amazon RDS | Almacena información estructurada |
| Base de datos NoSQL | Amazon DynamoDB | Gestiona datos flexibles y de acceso rápido |
| Almacenamiento de archivos | Amazon S3 | Guarda imágenes y archivos |
| Mensajería | Amazon SQS | Permite comunicación asíncrona |

> Modifica la tabla para que coincida con los componentes de tu diagrama y con lo visto en clase.

## Evidencia
Guarda el diagrama final como `diagrama-final.png` dentro de esta carpeta y agrega aquí una vista:

![Diagrama de arquitectura](diagrama-final.png)

## Reflexión
Esta actividad me ayudó a comprender cómo se puede organizar una aplicación mediante microservicios y cómo trasladar sus componentes a servicios administrados de AWS. Aprendí que cada servicio tiene una función específica y que elegir correctamente dónde ejecutar, almacenar y comunicar los datos facilita la escalabilidad. En producción también consideraría la seguridad, los costos y la disponibilidad.
