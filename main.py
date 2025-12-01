# main.py
import time
from otp import generate_otp, generate_random_otp, verify_otp
from email_service import send_email
from utils import get_user_input

def main():
    otp = generate_otp()  # Or use generate_random_otp() for a random OTP
    
    user_email = get_user_input("Enter your email to receive OTP: ")
    
    send_email(otp, user_email)
    user_input = get_user_input("Enter the OTP received in your email: ")

    
    if verify_otp(user_input, otp):
        print("OTP Verified Successfully!")
    else:
        print("Invalid OTP!")

if __name__ == "__main__":
    main()
    
