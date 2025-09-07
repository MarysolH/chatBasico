import sqlite3

# =====================================================
    # para consultar los mensajes guardados en chat.db
# =====================================================

# Conectar a la base de datos
conn = sqlite3.connect("chat.db")
cursor = conn.cursor()

# Ejecutar consulta
cursor.execute("SELECT * FROM mensajes;")
filas = cursor.fetchall()

# Mostrar resultados
print("\n📄 Mensajes guardados en chat.db:\n")
print("{:<5} {:<20} {:<20} {:<15}".format("ID", "Contenido", "Fecha", "IP Cliente"))
print("-"*65)
for fila in filas:
    id_, contenido, fecha, ip = fila
    print("{:<5} {:<20} {:<20} {:<15}".format(id_, contenido, fecha, ip))

# Cerrar conexión
conn.close()