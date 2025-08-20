import sqlite3

conn=sqlite3.connect("gaonauto.db")
cursor=conn.cursor()

# Driver table
cursor.execute("""CREATE TABLE IF NOT EXISTS drivers(id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,status TEXT
)
""")
#Ride table
cursor.execute("""
CREATE TABLE IF NOT EXISTS rides(
    id INTEGER PRIMARY KEY AUTOINCREMENT,passenger_location TEXT,
    driver_id INTEGER,
    status TEXT,
    otp TEXT,
    FOREIGN KEY(driver_id) REFERENCES drivers(id)
)
""")

conn.commit()
conn.close()
# print("Database created successfully!")