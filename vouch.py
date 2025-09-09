import discord
import asyncio
import random
import string
import asyncio

TOKEN = ""
CHANNEL_ID = 1414980238089392209


BLUE = "\033[94m"
RESET = "\033[0m"

print(f"{BLUE}"
      "$$$$$$$\\   $$$$$$\\  $$$$$$$\\  $$\\      $$\\ $$$$$$$$\\ $$$$$$$$\\  $$$$$$\\  $$\\   $$\\ \n"
      "$$  __$$\\ $$  __$$\\ $$  __$$\\ $$$\\    $$$ |$$  _____|\\__$$  __|$$  __$$\\ $$$\\  $$ |\n"
      "$$ |  $$ |$$ /  $$ |$$ |  $$ |$$$$\\  $$$$ |$$ |         $$ |   $$ /  $$ |$$$$\\ $$ |\n"
      "$$$$$$$\\ |$$$$$$$$ |$$ |  $$ |$$\\$$\\$$ $$ |$$$$$\\       $$ |   $$$$$$$$ |$$ $$\\$$ |\n"
      "$$  __$$\\ $$  __$$ |$$ |  $$ |$$ \\$$$  $$ |$$  __|      $$ |   $$  __$$ |$$ \\$$$$ |\n"
      "$$ |  $$ |$$ |  $$ |$$ |  $$ |$$ |\\$  /$$ |$$ |         $$ |   $$ |  $$ |$$ |\\$$$ |\n"
      "$$$$$$$  |$$ |  $$ |$$$$$$$  |$$ | \\_/ $$ |$$$$$$$$\\    $$ |   $$ |  $$ |$$ | \\$$ |\n"
      "\\_______/ \\__|  \\__|\\_______/ \\__|     \\__|\\________|   \\__|   \\__|  \\__|\\__|  \\__|\n"
      f"{RESET}")


# Cryptocurrency Prices (Randomized in this range)
crypto_prices = {
    "LTC": (85, 100),
    "ETH": (2100, 2500),
    "SOL": (150, 200),
    "BTC": (80000, 85000),
}

# Crypto Thumbnail URLs
crypto_thumbnails = {
    "LTC": "https://media.discordapp.net/attachments/1271979893680246794/1271980697480855655/Groupe_22.png",
    "ETH": "https://media.discordapp.net/attachments/1271979893680246794/1271980639020908594/Groupe_21.png",
    "SOL": "https://media.discordapp.net/attachments/1271979893680246794/1271980590698336318/image.png",
    "BTC": "https://media.discordapp.net/attachments/1271979893680246794/1271980615981596764/Groupe_14.png",
}

# Block Explorer URLs
explorer_urls = {
    "LTC": ("View on BlockCypher", "https://blockcypher.com/"),
    "BTC": ("View on BlockCypher", "https://blockcypher.com/"),
    "ETH": ("View on Etherscan", "https://etherscan.io/"),
    "SOL": ("View on Solscan", "https://solscan.io/"),
}

# Transaction ID Generator
def random_txid():
    return f"{random.randint(100000, 999999)}e0...{random.randint(100000, 999999)}d2"

# Generate Random Crypto Data
def generate_crypto_data(crypto):
    amount = round(random.uniform(0.1, 2), 8)
    price = random.uniform(*crypto_prices[crypto])
    usd_value = round(amount * price, 2)
    return amount, usd_value, random_txid()

# Weighted Crypto Selection
embed_weights = ["LTC"] * 4 + ["ETH", "SOL"] * 2 + ["BTC"]

# Discord Bot Setup
intents = discord.Intents.default()
client = discord.Client(intents=intents)

class ViewButton(discord.ui.View):
    def __init__(self, crypto):
        super().__init__()
        label, url = explorer_urls[crypto]
        self.add_item(discord.ui.Button(label=label, url=url))

async def send_random_embed():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)

    if channel is None:
        print("Invalid channel ID!")
        return

    while not client.is_closed():
        crypto = random.choice(embed_weights)
        amount, usd_value, txid = generate_crypto_data(crypto)

        embed = discord.Embed(title=f"{crypto} Deal Complete", color=discord.Color.green())
        embed.add_field(name="Amount", value=f"`{amount}` {crypto} (${usd_value} USD)", inline=False)
        embed.add_field(name="Sender", value="``Anonymous``", inline=True)
        embed.add_field(name="Receiver", value="``Anonymous``", inline=True)
        embed.add_field(name="Transaction", value=f"{txid} [(View Transaction)]({explorer_urls[crypto][1]})", inline=False)
        embed.set_thumbnail(url=crypto_thumbnails[crypto])
        
        await channel.send(embed=embed, view=ViewButton(crypto))
        print(f"Sent {crypto} embed with {amount} {crypto} (${usd_value} USD)")

        # Random interval between 4 to 10 minutes
        sleep_time = random.randint(240, 600)
        await asyncio.sleep(sleep_time)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    client.loop.create_task(send_random_embed())

client.run(TOKEN)
