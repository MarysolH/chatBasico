# Programación sobre redes - Comisión E 2025
# PFO1 – Chat Cliente-Servidor con Sockets y SQLite

## Descripción
Este proyecto es la implementación de un chat básico cliente-servidor en Python usando sockets TCP/IP.  
Los mensajes enviados por los clientes se guardan en una base de datos SQLite (`chat.db`) con los siguientes campos:

- `id`: Identificador único del mensaje (autoincremental)
- `contenido`: Texto del mensaje
- `fecha_envio`: Timestamp del momento de envío
- `ip_cliente`: IP del cliente que envió el mensaje

El servidor responde al cliente con un mensaje de confirmación:  
Mensaje recibido: `<timestamp>`

Ejemplo: [Servidor] Mensaje recibido: 2025-09-01 23:16:44

## Requisitos
- Python 3.8 o superior
- Librerías estándar de Python (`socket`, `threading`, `sqlite3`, `datetime`)

## Estructura de la carpeta
```
📁 chatBasico/
│
├── 📄 server.py       # Servidor de sockets
├── 📄 client.py       # Cliente para enviar mensajes
├── 📄 ver_mensajes.py # Script para ver los mensajes guardados en  chat.db
├── 📄 chat.db         # Base de datos SQLite (se crea automáticamente)
└── 📄 README.md       # Documentación del proyecto
```


## Ejecución
### 1. Iniciar el servidor
Abrir una terminal en la carpeta del proyecto y ejecutar:

    python server.py

Salida esperada:

    [DB] Base de datos inicializada correctamente
    [SERVIDOR] Escuchando en localhost:5000 ...
El servidor escuchará en localhost:5000 y creará la base de datos `chat.db` si no existe.

### 2. Conectar un cliente
Abrir otra terminal en la misma carpeta y ejecutar:

    python client.py
El cliente se conectará al servidor y pedirá ingresar mensajes.

    [CLIENTE] Conectado a localhost:5000
    Escriba mensaje ("éxito" para salir):

### 3. Enviar mensajes
- Escribe cualquier texto y presiona Enter → el servidor lo guarda en la DB y devuelve confirmación con timestamp.
- Escribe éxito → el cliente se desconectará.
```
Escriba mensaje ("éxito" para salir): hola
[SERVIDOR]: Mensaje recibido: 2025-09-07 11:36:47
Escriba mensaje ("éxito" para salir): ejemplo
[SERVIDOR]: Mensaje recibido: 2025-09-07 11:36:56
Escriba mensaje ("éxito" para salir): salir
[SERVIDOR]: Mensaje recibido: 2025-09-07 11:37:02
Escriba mensaje ("éxito" para salir): exito
[SERVIDOR]: Mensaje recibido: 2025-09-07 11:37:07
Escriba mensaje ("éxito" para salir): éxito
[CLIENTE] Conexión cerrada.
```

### 4. Ver los mensajes guardados
En la terminal 

    python ver_mensajes.py

Salida esperada

```
    📄 Mensajes guardados en chat.db:

ID    Contenido            Fecha                IP Cliente
-----------------------------------------------------------------  
1     hola                 2025-09-07 11:36:47  127.0.0.1
2     ejemplo              2025-09-07 11:36:56  127.0.0.1
3     salir                2025-09-07 11:37:02  127.0.0.1
4     exito                2025-09-07 11:37:07  127.0.0.1
    
```

## Manejo de Errores
- Si el puerto está ocupado, el servidor muestra un error y se cierra.).
- Si la base de datos no es accesible, también muestra error.
- El cliente maneja desconexiones y errores de red.

## Repositorio
El proyecto se encuentra disponible en GitHub:

[https://github.com/MarysolH/chatBasico.git](https://github.com/MarysolH/chatBasico.git)
## Autor
Marysol Haedo - Comisión E 2025

