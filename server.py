import socket
import threading
import sqlite3
from datetime import datetime
from typing import Tuple, Optional

class ServidorChat:
    # ===========================
    # Inicializar servidor
    # ===========================
    def __init__(self, host: str = "localhost", port: int = 5000, db_path: str = "chat.db", backlog: int = 5):
        # Configuración de host, puerto, DB y lista de hilos
        self.host = host
        self.port = port
        self.db_path = db_path
        self.backlog = backlog
        self.servidor_socket: Optional[socket.socket] = None
        self.hilos_clientes = []          # Lista de hilos por cliente
        self.db_lock = threading.Lock()   # Lock para concurrencia en la DB

    # ===========================
    # Iniciar base de datos
    # ===========================
    def inicializar_db(self) -> None:
        # Crea tabla "mensajes" si no existe
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS mensajes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        contenido TEXT NOT NULL,
                        fecha_envio TEXT NOT NULL,
                        ip_cliente TEXT NOT NULL
                    )
                """)
                conn.commit()
                print(f"[DB] Base de datos inicializada correctamente")
        except sqlite3.Error as e:
            print(f"[ERROR][DB] No se pudo inicializar la base de datos: {e}")
            raise

    # ===========================
    # Guardar mensaje en DB
    # ===========================
    def guardar_mensaje(self, contenido: str, ip_cliente: str) -> None:
         # Inserta un mensaje en la tabla con fecha y IP del cliente
        try:
            with self.db_lock:  # Lock para evitar problemas en accesos concurrentes
                with sqlite3.connect(self.db_path) as conn:
                    cursor = conn.cursor()
                    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    cursor.execute(
                        "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
                        (contenido, fecha, ip_cliente)
                    )
                    conn.commit()
        except sqlite3.Error as e:
            print(f"[ERROR][DB] No se pudo guardar el mensaje: {e}")
            raise

    # ===========================
    # Inicializar socket
    # ===========================
    def inicializar_socket(self) -> None:
        # Crea, configura y pone en escucha el socket del servidor
        try:
            self.servidor_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.servidor_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Reutilizar puerto
            self.servidor_socket.bind((self.host, self.port))   # Asociar socket al host y puerto
            self.servidor_socket.listen(self.backlog)           # Poner en modo escucha
            print(f"[SERVIDOR] Escuchando en {self.host}:{self.port} ...")
        except OSError as e:
            print(f"[ERROR][SOCKET] No se pudo iniciar el servidor: {e}")
            if self.servidor_socket is not None:
                try:
                    self.servidor_socket.close()
                except Exception:
                    pass
            raise

    # ===========================
    # Aceptar conexiones entrantes
    # ===========================
    def aceptar_conexiones(self) -> None:
         # Acepta clientes y lanza un hilo por cada conexión
        assert self.servidor_socket is not None, "Socket no inicializado"
        try:
            while True:
                cliente_socket, direccion = self.servidor_socket.accept()
                # Crear hilo para manejar cliente
                hilo = threading.Thread(
                    target=self.manejar_cliente,
                    args=(cliente_socket, direccion),
                    daemon=True
                )
                hilo.start()
                self.hilos_clientes.append(hilo)
        except KeyboardInterrupt:
            print("\n[SERVIDOR] Interrupción recibida. Cerrando...")
        finally:
            self.cerrar()

    # ===========================
    # Manejar comunicación con un cliente
    # ===========================
    def manejar_cliente(self, cliente_socket: socket.socket, direccion: Tuple[str, int]) -> None:
        # Recibe mensajes de un cliente y los guarda en DB
        ip_cliente = direccion[0]
        print(f"[+] Nueva conexión desde {ip_cliente}")
        try:
            while True:
                datos = cliente_socket.recv(1024)
                if not datos:
                    break   # Cliente cerró conexión
                mensaje = datos.decode(errors="ignore").strip()
                if mensaje.lower() == "éxito":  # Palabra clave para desconectar
                    break
                try:
                    self.guardar_mensaje(mensaje, ip_cliente)
                    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    respuesta = f"Mensaje recibido: {ts}"
                    cliente_socket.sendall(respuesta.encode())
                except sqlite3.Error:
                    cliente_socket.sendall(b"Error al guardar el mensaje.")
        except ConnectionResetError:
            print(f"[!] Conexión reiniciada por {ip_cliente}")
        except Exception as e:
            print(f"[ERROR] Cliente {ip_cliente}: {e}")
        finally:
            try:
                cliente_socket.close()
            except Exception:
                pass
            print(f"[-] Conexión cerrada: {ip_cliente}")

    # ===========================
    # Cerrar servidor
    # ===========================
    def cerrar(self) -> None:
        # Cierra el socket principal del servidor
        if self.servidor_socket is not None:
            try:
                self.servidor_socket.close()
            except Exception:
                pass
            finally:
                self.servidor_socket = None
        print("[SERVIDOR] Apagado.")

    # ===========================
    # Ejecutar servidor
    # ===========================
    def ejecutar(self) -> None:
        # Inicializa DB, socket y comienza a aceptar conexiones
        self.inicializar_db()
        self.inicializar_socket()
        self.aceptar_conexiones()


if __name__ == "__main__":
    servidor = ServidorChat()
    servidor.ejecutar()