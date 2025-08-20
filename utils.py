import random

def calculate_fare(distance_km):
    base_fare = 20
    rate_per_km = 10
    total_fare = base_fare + (rate_per_km * distance_km)
    return total_fare

def generate_otp():
    return str(random.randint(1000,
9999)) # 4-digit OTP