import requests
import json
from config import WHATSAPP_TOKEN, PHONE_NUMBER_ID, RECEIVER_NUMBER

def send_whatsapp_message(job):
    """
    Sends a WhatsApp message using the Cloud API.
    """
    url = f"https://graph.facebook.com/v17.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }

    message_body = f"""🚀 New Tech Job Found!

📌 Title: {job['title']}
🧩 Category: {job.get('category', 'N/A')}
📝 Description: {job['description'][:200]}...
🔗 Link: {job['url']}
🌐 Site: {job.get('website', 'Unknown')}

Sent automatically by the Job Scraper Bot 🤖"""

    data = {
        "messaging_product": "whatsapp",
        "to": RECEIVER_NUMBER,
        "type": "text",
        "text": {"body": message_body}
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        print(f"✅ Message sent for job: {job['title']}")
        return True
    except Exception as e:
        print(f"❌ Failed to send WhatsApp message: {e}")
        try:
             print(f"Response: {response.text}")
        except:
             pass
        return False
