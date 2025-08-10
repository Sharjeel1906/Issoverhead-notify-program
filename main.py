import requests
from datetime import datetime
import smtplib,time
MY_LAT = 30.375320 # Your latitude
MY_LONG = 69.345116 # Your longitude


def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    #Your position is within +5 or -5 degrees of the ISS position.
    if 25<=iss_latitude<=35 and 65<=iss_longitude<=75:
        return True

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}
def is_night():
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()
    hour = time_now.hour

    if sunset<=hour or hour<=sunrise:
        return True


while True:
    time.sleep(60)
    if is_iss_overhead() and is_night():
        with smtplib.SMTP("smtp@gmail.com") as connection:
            connection.starttls()
            connection.login(user="abc@gmail.com",password="Your Passkey")
            connection.sendmail(from_addr="abc@gmail.com",to_addrs="abc@gmail.com",
                                msg="Subject:Iss_overhead\n \n Iss is overhead. PLease GO outside and take a look.                                                                                  " )

