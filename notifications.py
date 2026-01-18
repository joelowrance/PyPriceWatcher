import requests
import os
import logging

def send_discord_notification(product_name, current_price, product_url, webhook_url=None):
    """
    Sends a notification to a Discord webhook.
    
    Args:
        product_name (str): The name of the product.
        current_price (float): The current price of the product.
        product_url (str): The URL of the product.
        webhook_url (str, optional): The Discord webhook URL. If not provided, 
                                     it looks for DISCORD_WEBHOOK_URL in environment variables.
    """
    if webhook_url is None:
        webhook_url = os.environ.get('DISCORD_WEBHOOK_URL')
        
    if not webhook_url:
        logging.warning("No DISCORD_WEBHOOK_URL configrued. Skipping notification.")
        return

    message = {
        "content": "🚨 **Price Drop Alert!** 🚨",
        "embeds": [
            {
                "title": f"Deal Found: {product_name}",
                "description": f"The price is now **${current_price:.2f}**!",
                "url": product_url,
                "color": 5763719, # Greenish/Teal
                "fields": [
                    {
                        "name": "Check it out",
                        "value": f"[Click here to view on store]({product_url})"
                    }
                ],
                "footer": {
                    "text": "PyPriceWatcher Notification"
                }
            }
        ]
    }

    try:
        response = requests.post(webhook_url, json=message)
        response.raise_for_status()
        logging.info(f"Sent Discord notification for {product_name}")
    except Exception as e:
        logging.error(f"Failed to send Discord notification: {e}")
