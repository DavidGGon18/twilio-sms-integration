import os
import sys
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()
client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])

sid = sys.argv[1]
msg = client.messages(sid).fetch()

print("Status:", msg.status)
print("Error code:", msg.error_code)
print("Error message:", msg.error_message)