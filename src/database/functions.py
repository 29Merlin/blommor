from database.connection import db_cursor
from psycopg2.extensions import cursor

@db_cursor
def add_flower_type(cur: cursor, name:str) -> None:
    cur.execute(
        "INSERT INTO flower_types (name) VALUES (%s)",
        (name,)
    )

@db_cursor
def add_flower(
    cur: cursor,
    name: str,
    type_name: str,
    primary_color: str,
    price: float,
    stock: int = 1,
    description: str | None = None,
    image_filename: str | None = None,
) -> None:
    cur.execute(
        "SELECT id FROM flower_types WHERE name = %s",
        (type_name,)
    )
    type_id = cur.fetchone()
    if not type_id:
        raise ValueError("Flower type not found")
    cur.execute(
        """
        INSERT INTO flowers (
            name, type, primary_color, price, stock, description, image_filename
        ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (name, type_id[0], primary_color, price, stock, description, image_filename)
    )

@db_cursor
def get_all_flowers(cur: cursor) -> list[dict[str, object]]:
    cur.execute(
        """
        SELECT name, type, primary_color, price, stock, description, image_filename
        FROM available_flowers
        ORDER BY name
        """
    )
    rows = cur.fetchall()
    return [
        {
            "name": row[0],
            "type": row[1],
            "primary_color": row[2],
            "price": row[3],
            "stock": row[4],
            "description": row[5],
            "image_filename": row[6],
        }
        for row in rows
    ]

@db_cursor
def remove_flower(cur: cursor, name:str) -> None:
    cur.execute(
        "DELETE FROM flowers WHERE name = %s",
        (name,)
    )

@db_cursor
def update_flower_stock(cur: cursor, name:str, stock:int) -> None:
    cur.execute(
        "UPDATE flowers SET stock = %s WHERE name = %s",
        (stock, name)
    )
