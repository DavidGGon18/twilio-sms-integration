# Twilio SMS Integration (Python)

A small project I built to learn Twilio's Programmable Messaging API. I use Python to send an SMS and then check what happened to it. I wanted to try the API myself to see what kinds of issues the customer could run into, and I had some issues building the project and learned a lot about how this works.

## What's in here

- `send_sms.py` sends an SMS through Twilio's REST API.
- `check_status.py` takes a message SID and prints its status, error code, and error message.
- `ERRORS.md` is a log of the problems I ran into and how I solved them.

## Setup

You need Python 3 and a Twilio account. I used a trial account.

```bash
python -m venv venv
venv\Scripts\activate
pip install twilio python-dotenv
```

Create a `.env` file in the project folder:

```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1xxxxxxxxxx
MY_PHONE_NUMBER=+57xxxxxxxxxx (Very important to make sure the phone number here is correct and it matches with the one in the twilio Try out SMS section)
```

Don't upload this file to GitHub. It's already in `.gitignore`.

## How to use it

Send a message:

```bash
python send_sms.py
```

It prints the message SID and its first status (usually `queued`). Then check what happened with that SID:

```bash
python check_status.py SMxxxxxxxxxxxxxxxx
```

A message normally goes from `queued` to `sent` to `delivered`. If something goes wrong you'll see `undelivered` or `failed` with an error code and you will need to go to twilio.com and check the logs.

## Trial account limits I hit

- The message body has to be one of Twilio's predefined templates (for example `sms_order_confirmation`). Custom text is rejected unless you upgrade your account.
- You can only send to verified numbers, and only from the country you signed up with.
- Each verified number gets its own assigned Twilio number to send from.

## What I learned

- you need to make sure all the information is accurate and once it says delivered, check if you actually got the SMS and dont miss it like I did. 
- If you get an error code, check in twilio.com/docs/api/errors to check whats causing it to know how to fix it, for example when I got the error 572003, checked the link https://www.twilio.com/docs/api/errors/572006 and found out it was because the template I typed, was not allowed in the free-trial. 
- If you do not get the SMS, you checked the log that said that it was delivered and the information was accurate, try with a different template, it could have been held by the carrier, so trying with a different one could jumpstart it.
- Keeping credentials in a `.env` file instead of in the code.

## What I'd do next

I will try emails or whatsapp, see what kinds of issues could a customer run into when using the API. You have a lot of free whatsapp messages, emails, SMSs, even calls or videocalls, which is really helpful to try the software.