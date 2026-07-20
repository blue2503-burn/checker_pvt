import os
import requests

def send(title, description, color=65280):
    """
    Send a Discord embed.

    If DISCORD_WEBHOOK is not set, just print the message instead of crashing.
    """

    webhook = os.getenv("DISCORD_WEBHOOK")

    if not webhook:
        print("=" * 50)
        print("DISCORD_WEBHOOK is not set.")
        print("Discord message would have been:")
        print(title)
        print(description)
        print("=" * 50)
        return

    embed = {
        "title": title,
        "description": description,
        "color": color
    }

    try:
        r = requests.post(
            webhook,
            json={"embeds": [embed]},
            timeout=20
        )

        print("Discord Status:", r.status_code)

        if r.status_code not in (200, 204):
            print("Discord Response:")
            print(r.text)

    except Exception as e:
        print("Discord Error:", e)