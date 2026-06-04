from mcp.server.fastmcp import FastMCP
import sqlite3
from database import init_db, DB_NAME

init_db()

mcp = FastMCP("InventarioDB")

def get_connection():
    return sqlite3.connect(DB_NAME)

@mcp.tool()
def crear_producto(nombre: str, categoria: str, cantidad: int, precio: float) -> str:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
        (nombre, categoria, cantidad, precio)
    )

    conn.commit()
    conn.close()

    return "Producto creado exitosamente"

@mcp.tool()
def listar_productos() -> list:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")
    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "id": row[0],
            "nombre": row[1],
            "categoria": row[2],
            "cantidad": row[3],
            "precio": row[4]
        }
        for row in rows
    ]

if __name__ == "__main__":
    mcp.run()