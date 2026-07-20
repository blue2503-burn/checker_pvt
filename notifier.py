import os,requests
WEBHOOK=os.environ["DISCORD_WEBHOOK"]

def send(title,description,color=65280):
    embed={"title":title,"description":description,"color":color}
    requests.post(WEBHOOK,json={"embeds":[embed]},timeout=20)
