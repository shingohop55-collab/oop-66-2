import sqlite3


def connect_db():
    return sqlite3.connect("store.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def create_product(name, price, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (name, price, quantity)
        VALUES (?, ?, ?)
    """, (name, price, quantity))

    conn.commit()
    conn.close()
    print("Товар добавлен")


def read_products():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    if products:
        for product in products:
            print(product)
    else:
        print("Товаров нет")


def update_product(id, price):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET price = ?
        WHERE id = ?
    """, (price, id))

    conn.commit()
    conn.close()
    print("Цена товара обновлена")


def delete_product(id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (id,))

    conn.commit()
    conn.close()
    print("Товар удалён")


# Проверка работы CRUD
create_table()

create_product("Laptop", 75000, 5)
create_product("Mouse", 1200, 20)
create_product("Keyboard", 3500, 10)

print("Все товары:")
read_products()

update_product(1, 70000)

print("После обновления:")
read_products()

delete_product(2)

print("После удаления:")
read_products()