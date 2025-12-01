# otp.py
import pyotp
import random
import time

def generate_otp():
    """Generate a time-based OTP."""
    totp = pyotp.TOTP('base32secret3232')  # Secret key for OTP generation
    otp = totp.now()
    return otp

def generate_random_otp():
    """Generate a random 6-digit OTP."""
    otp = random.randint(100000, 999999)
    return otp

def verify_otp(user_input, otp):
    """Verify the OTP entered by the user."""
    if user_input == otp:
        return True
    return False
