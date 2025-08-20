import database

def show_ride_history():
    rides = database.get_all_rides()

    if not rides:
        print("Abhi tak koi rides nahi hui.")
        return

    print("\n=== Ride History Report ===")
    for ride in rides:
        ride_id = ride[0]
        location = ride[1]
        status = ride[2]
        driver_name = ride[3] if ride[3] else "Not Assigned"
        print(f"Ride ID: {ride_id}, Location: {location}, Driver: {driver_name}, Status: {status}")

if __name__ == "_main_":
    show_ride_history()

