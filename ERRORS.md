# Errors I ran into

Notes from building this project. I'm new to Twilio's API, so I wrote down every problem and how I got past it.

## 1. `to_` typo

My first run failed with `unexpected keyword argument 'to_'`. I had typed `to_` instead of `to`. Python even suggested "Did you mean 'to'?", so I noticed I made a mistake when coding. 

## 2. Python not found on Windows

Since Im more used to Linux commands, I typed them how I knew them and then I realized that (`python3`, `source venv/bin/activate`) and they wouldnt work in Windows. Python wasn't installed, and Windows was sending `python3` to the Microsoft Store. I installed Python from python.org with "Add to PATH" checked and used `python -m venv venv` and `venv\Scripts\activate` instead.

## 3. `IndexError` in check_status.py

I ran `python check_status.py` without a message SID, so `sys.argv[1]` didn't exist. The fix was to paste the SID after typing python send_sms.py. I also added a short check so the script prints how to use it instead of crashing.

## 4. Error 572006: Invalid template name

Twilio rejected my message because trial accounts can only send predefined templates, not custom text. I changed the body to a template name (`sms_order_confirmation`) and it worked. At first it looked like a bug in my code, but it was an account limitation.

## 5. Error 572002: no trial number for this destination

Since I was not getting the SMS, I decided to change the `to` number to a US number and got this error. On a trial, each verified recipient has its own assigned Twilio number, and the new number wasn't a verified recipient. Then a pop up appeared saying that the phone number does not belong to the signup country. And it led me to the next error.

## 6. "Phone number does not belong to the signup country"

I tried to verify a US number and Twilio refused. Trial verification only works with numbers from the country you signed up with. So I went back to my own number.

## 7. Status said `delivered`, but nothing arrived

This one took the longest. `check_status.py` showed `delivered`, but my phone got nothing. I checked the To number in the Messaging logs, spam folder, a different template and nothing. Then I wanted to try sending a different one and thats when I used the sms_2fa default template and the second message did arrive and noticed I had received the 1st one, I was just expecting a different kind of message and since I didnt pay enough attention to what the 1st message said, I didnt notice that the message was just delivered and started checking everything else, but once I sent the 2fa and I read the message that said do not share it, noticed that the 1st message arrived couple of mins ago when I thought It didnt. So from that I learned that even though the API works perfectly fine, there is still a little bit of room for human error.

