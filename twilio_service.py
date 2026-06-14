# ============================================================
# notifications/twilio_service.py
# Sends WhatsApp and SMS notifications via Twilio API
# Twilio is used for: WhatsApp Business API + SMS alerts
# ============================================================

import os
from twilio.rest import Client

# Load Twilio credentials from environment variables
# Set these in your .env file:
#   TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
#   TWILIO_AUTH_TOKEN=your_auth_token
#   TWILIO_PHONE_NUMBER=+1234567890  (your Twilio number)
#   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886  (Twilio sandbox)

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN  = os.getenv("TWILIO_AUTH_TOKEN")
FROM_PHONE  = os.getenv("TWILIO_PHONE_NUMBER")
FROM_WA     = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")


def get_twilio_client():
    """Create and return a Twilio client."""
    if not ACCOUNT_SID or not AUTH_TOKEN:
        print("⚠️  Twilio credentials not set. Notifications won't be sent.")
        return None
    return Client(ACCOUNT_SID, AUTH_TOKEN)


def send_sms(to_number: str, message: str) -> bool:
    """
    Send an SMS message via Twilio.

    Args:
        to_number: Recipient's phone number, e.g. "+919876543210"
        message: The text message to send

    Returns:
        True if sent successfully, False otherwise
    """
    client = get_twilio_client()
    if not client:
        return False

    try:
        msg = client.messages.create(
            body=message,
            from_=FROM_PHONE,
            to=to_number
        )
        print(f"✅ SMS sent to {to_number} | SID: {msg.sid}")
        return True

    except Exception as e:
        print(f"❌ SMS failed to {to_number}: {e}")
        return False


def send_whatsapp(to_number: str, message: str) -> bool:
    """
    Send a WhatsApp message via Twilio.

    Args:
        to_number: Recipient's WhatsApp number, e.g. "+919876543210"
                   (will be prefixed with 'whatsapp:' automatically)
        message: The text message to send

    Returns:
        True if sent successfully, False otherwise
    """
    client = get_twilio_client()
    if not client:
        return False

    # Format number for WhatsApp
    if not to_number.startswith("whatsapp:"):
        to_number = f"whatsapp:{to_number}"

    try:
        msg = client.messages.create(
            body=message,
            from_=FROM_WA,
            to=to_number
        )
        print(f"✅ WhatsApp sent to {to_number} | SID: {msg.sid}")
        return True

    except Exception as e:
        print(f"❌ WhatsApp failed to {to_number}: {e}")
        return False


def send_notification(to_number: str, message: str, channel: str) -> bool:
    """
    Unified send function — routes to SMS or WhatsApp based on channel.

    Args:
        to_number: Recipient phone number
        message: Notification message
        channel: "sms", "whatsapp", or "app" (app = no Twilio needed)
    """
    if channel == "sms":
        return send_sms(to_number, message)
    elif channel == "whatsapp":
        return send_whatsapp(to_number, message)
    else:
        # "app" channel = browser push (handled separately)
        print(f"📱 App notification queued: {message}")
        return True
