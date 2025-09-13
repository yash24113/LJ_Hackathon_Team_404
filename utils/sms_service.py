from twilio.rest import Client
import os

def send_sms_twilio(to_number, message):
    """Sends an SMS using the Twilio API."""
    account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
    auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
    twilio_number = "+15017122661"

    if not account_sid or not auth_token:
        print("Twilio credentials not found. Please set TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN environment variables.")
        return

    client = Client(account_sid, auth_token)
    try:
        message = client.messages.create(
            to=to_number, 
            from_=twilio_number,
            body=message
        )
        print(f"SMS sent successfully! SID: {message.sid}")
    except Exception as e:
        print(f"Error sending SMS: {e}")