from utils import generate_otp
import sqlite3

DB_NAME = "gaonauto.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def add_driver(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO drivers (name, status) VALUES (?, 'available')", (name,))
    conn.commit()
    conn.close()
    print(f"Driver {name} added successfully.")

def get_available_driver():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM drivers WHERE status='available'")
    driver = cur.fetchone()
    conn.close()
    return driver

def assign_ride(location, driver_id):
    conn = get_connection()
    cur = conn.cursor()
    otp = generate_otp()
    cur.execute("INSERT INTO rides (passenger_location, driver_id, status,otp) VALUES (?, ?, ?, ?)", (location, driver_id, "assigned", otp))
    cur.execute("UPDATE drivers SET status='busy' WHERE id=?", (driver_id,))
    conn.commit()
    conn.close()

    print(f" Ride assigned! OTP for verification: {otp}")
    return otp

def complete_ride(driver_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE rides SET status='completed' WHERE driver_id=? AND status='assigned'", (driver_id,))
    cur.execute("UPDATE drivers SET status='available' WHERE id=?", (driver_id,))
    conn.commit()
    conn.close()

def get_all_rides():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""SELECT rides.id,
                rides.passenger_location, rides.status, drivers.name
                FROM rides
                LEFT JOIN drivers ON rides.driver_id = drivers.id""")
    data = cur.fetchall()
    conn.close()
    return data

def get_latest_ride_id():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id FROM rides ORDER BY id DESC LIMIT 1")
    result = cur.fetchone()
    conn.close()
    return result[0] if result else None
