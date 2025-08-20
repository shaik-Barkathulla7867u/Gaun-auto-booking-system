
import utils
import database
import sqlite3

def passenger_interface():
    print("==== Welcome to Gaon Auto Booking ====")
    location = input("Apka location likhiye (ex: masjid ke paas): ")
    distance = float(input("Estimated distance (in km): "))

    fare = utils.calculate_fare(distance)
    print(f"Estimated Fare: ₹{fare}")
    confirm =input("kay ride book karna hai? (yes/no): ")
    if confirm.lower() != 'yes':
        print("Ride cancel kar di gayi.")
        return
def verify_otp(ride_id, user_otp):
    conn = sqlite3.connect("gaonauto.db")
    cur = conn.cursor()

    cur.execute("SELECT otp FROM rides WHERE id = ?", (ride_id,))
    result = cur.fetchone()

    if result and int(user_otp) == result[0]:
        print(" OTP matched! Ride verified.")
        cur.execute("UPDATE rides SET status = 'in-progress' WERE id = ?",
                    (ride_id))
        conn.commit()
    else:
        print(" OTP incorrect. Try again.")
        conn.close()

    driver = database.get_available_driver()
    if driver:
        print(f"Auto mil gaya! Driver: {driver[1]} (ID: {driver[0]})")
        database.assign_ride(location, driver[0])
    else:
        print("Koi auto abhi available nahi hai. Thoda waqt baad koshish karein.")

if __name__ == "__main__":
    passenger_interface()