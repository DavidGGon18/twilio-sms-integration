import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])

message = client.messages.create(

    body = "sms_2fa", 
    from_=os.environ["TWILIO_PHONE_NUMBER"],
    to=os.environ["MY_PHONE_NUMBER"]
)

print("SID:", message.sid)
print("Status:", message.status)