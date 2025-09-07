from typing import Optional
import socket

class ClienteChat:
    # ===========================
    # Inicializar cliente
    # ===========================
    def __init__(self, host: str = "localhost", port: int = 5000):
        # Configuración de host y puerto, y creación del socket
        self.host = host
        self.port = port
        self.socket: Optional[socket.socket] = None  # se inicializa en conectar()

    # ===========================
    # Conectar al servidor
    # ===========================
    def conectar(self) -> bool:
        """
        Intenta conectarse al servidor.
        Retorna True si la conexión fue exitosa, False si falla.
        """
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # crear socket aquí
            self.socket.connect((self.host, self.port))
            print(f"[CLIENTE] Conectado a {self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"[CLIENTE][ERROR] No se pudo conectar: {e}")
            return False

    # ===========================
    # Enviar mensajes al servidor
    # ===========================
    def enviar_mensajes_hasta_exito(self) -> None:
        """
        Permite al usuario enviar múltiples mensajes hasta que escriba "éxito".
        - Envía mensaje al servidor
        - Recibe confirmación con timestamp
        - Maneja errores y cierre de conexión
        """
        if not self.conectar():
            return

        try:
            while True:
                # Entrada del usuario
                mensaje = input('Escriba mensaje ("éxito" para salir): ').strip()

                # Enviar mensaje al servidor
                self.socket.sendall(mensaje.encode())

                # Condición de salida
                if mensaje.lower() == "éxito":
                    break

                # Recibir respuesta del servidor
                data = self.socket.recv(1024)
                if not data:
                    print("[CLIENTE] Conexión cerrada por el servidor.")
                    break
                print("[SERVIDOR]:", data.decode(errors="ignore"))

        except KeyboardInterrupt:
            print("\n[CLIENTE] Interrumpido por el usuario.")
        except Exception as e:
            print(f"[CLIENTE][ERROR] {e}")
        finally:
            # Cerrar socket
            self.cerrar()

    # ===========================
    # Cerrar conexión
    # ===========================
    def cerrar(self) -> None:
        """Cierra el socket del cliente"""
        if self.socket is not None:
            try:
                self.socket.close()
            except Exception:
                pass
            finally:
                self.socket = None
        print("[CLIENTE] Conexión cerrada.")

    # ===========================
    # Ejecutar cliente
    # ===========================
    def ejecutar(self) -> None:
        """Método principal: conecta al servidor y permite enviar mensajes"""
        self.enviar_mensajes_hasta_exito()



if __name__ == "__main__":
    cliente = ClienteChat()
    cliente.enviar_mensajes_hasta_exito()