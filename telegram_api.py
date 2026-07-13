import requests

# ==========================================
# Telegram Configuration
# ==========================================
BOT_TOKEN = "8887709947:AAFiFPKLBcRI9u7aPecXlcCvmpspj4Gtrxc"
CHAT_ID = "-5117785047"      # Replace with your group chat ID

# ==========================================
# Alert Message
# ==========================================
POOL_NAME = "Pool A"
SECTION = "Section 3"

message = f"""🚨 DROWNING ALERT 🚨

Drowning detected at {POOL_NAME} - {SECTION}

Please respond immediately.
"""

# ==========================================
# Send Telegram Message
# ==========================================
TELEGRAM_BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def send_message(message: str) -> bool:
    """
    Send a text message to the configured Telegram group.

    Returns:
        True if Telegram accepts the message.
        False if sending fails.
    """

    payload = {
        "chat_id": CHAT_ID,
        "text": message,
    }

    try:
        response = requests.post(
            TELEGRAM_BASE_URL,
            data=payload,
            timeout=5,
        )

        response.raise_for_status()

        result = response.json()

        if result.get("ok"):
            print("Telegram message sent successfully.")
            return True

        print(f"Telegram rejected the message: {result}")
        return False

    except requests.exceptions.Timeout:
        print("Telegram request timed out.")
        return False

    except requests.exceptions.ConnectionError:
        print("No Internet connection to Telegram.")
        return False

    except requests.exceptions.HTTPError as error:
        print(f"Telegram HTTP error: {error}")
        return False

    except requests.exceptions.RequestException as error:
        print(f"Telegram request error: {error}")
        return False


def send_drowning_alert(pool_name: str, section: str) -> bool:
    """
    Generate and send a drowning alert.
    """
    message = (
        "🚨 DROWNING ALERT 🚨\n\n"
        f"Drowning detected at {pool_name} - {section}\n\n"
        "Please respond immediately."
    )

    return send_message(message)


def send_rescue_completed(pool_name: str, section: str) -> bool:
    """
    Send a rescue-operation completion message.
    """
    message = (
        "✅ RESCUE OPERATION UPDATE\n\n"
        f"Rescue operation completed at {pool_name} - {section}.\n\n"
        "Please verify the victim's condition."
    )

    return send_message(message)