import sqlite3

conn = sqlite3.connect("cinema.db")
cur = conn.cursor()

# Создание таблиц
cur.execute("""CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL)""")

cur.execute("""CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL)""")

cur.execute("""CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    movie_id INTEGER NOT NULL,
    rating INTEGER CHECK(rating >= 1 AND rating <= 10))""")

# Пользователи
cur.executemany("INSERT INTO users (name) VALUES (?)", [
    ("Iskender",), ("Aizat",), ("Damir",), ("Saltanat",), ("Nurlan",)])

# Фильмы
cur.executemany("INSERT INTO movies (title, genre) VALUES (?, ?)", [
    ("Inception", "Sci-Fi"),
    ("The Dark Knight", "Action"),
    ("Interstellar", "Sci-Fi"),
    ("Parasite", "Thriller"),
    ("Forrest Gump", "Drama")])

# Отзывы
cur.executemany("INSERT INTO reviews (user_id, movie_id, rating) VALUES (?, ?, ?)", [
    (1,1,9),(1,2,10),(2,1,8),(2,3,9),(3,2,7),
    (3,4,10),(4,3,6),(4,5,8),(5,1,9),(5,4,7),
    (1,5,10),(2,2,8)])

conn.commit()

# ЧАСТЬ 2 — JOIN
print("=== Пользователь + Фильм + Оценка ===")
cur.execute("""
    SELECT users.name, movies.title, reviews.rating
    FROM reviews
    JOIN users ON reviews.user_id = users.id
    JOIN movies ON reviews.movie_id = movies.id""")
for row in cur.fetchall():
    print(row)

print("\n=== Все фильмы (даже без отзывов) ===")
cur.execute("""
    SELECT movies.title, movies.genre, reviews.rating
    FROM movies
    LEFT JOIN reviews ON movies.id = reviews.movie_id""")
for row in cur.fetchall():
    print(row)

# ЧАСТЬ 3 — Агрегации
print("\n=== Средняя, макс, мин оценка по фильмам ===")
cur.execute("""
    SELECT movies.title, ROUND(AVG(reviews.rating), 2),
           MAX(reviews.rating), MIN(reviews.rating)
    FROM movies
    JOIN reviews ON movies.id = reviews.movie_id
    GROUP BY movies.id""")
for row in cur.fetchall():
    print(row)

conn.close()