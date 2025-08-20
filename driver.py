import database

def driver_interface():
    print("==== Driver Terminal ====")
    driver_id = int(input("Apka driver ID daliye: "))

    while True:
        otp_input = input("Passenger se OTP puchho: ")
        if database.verify_otp(driver_id, otp_input):
            database.complete_ride(driver_id)
            print("✅ Ride verified and completed.")
            break
        else:
            print("❌ Galat OTP! Dobara try karo.")

# 👇 Yeh part sabse important hai
if __name__ == "_main_":
    driver_interface()