import discord
from discord.ext import commands
import random
import string
import asyncio

# ⚠️ Never hardcode your real token in public code
TOKEN = ""
GUILD_ID = 1402958218338238504
CATEGORY_ID = 1414980592616996944  # Replace with your ticket category ID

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
      f"{RESET}"
)

intents = discord.Intents.all()
intents.guilds = True
intents.messages = True
intents.message_content = True
intents.guild_messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

length = 25  # Random string length
random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))


class TicketButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Create Ticket", style=discord.ButtonStyle.green, emoji="🔧")
    async def create_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)

        guild = interaction.guild
        if guild is None:
            await interaction.followup.send("Error: Guild not found.", ephemeral=True)
            return

        support_role = discord.utils.get(guild.roles, name="Support")
        if support_role is None:
            await interaction.followup.send("Error: Support role not found!", ephemeral=True)
            return

        ticket_number = random.randint(1000, 9999)
        category = discord.utils.get(guild.categories, id=CATEGORY_ID) if CATEGORY_ID else None

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
            support_role: discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }

        ticket_channel = await guild.create_text_channel(
            name=f"ticket-{ticket_number}",
            category=category,
            overwrites=overwrites
        )

        embed = discord.Embed(
            title="Ticket Created",
            description=(
                "**Please state a brief explanation of your question, and support will be with you shortly!**\n"
                "**If you have an issue with an open ticket, please provide a description of the issue and ticket number.**"
            ),
            color=discord.Color.green()
        )

        await ticket_channel.send(f"```{random_string}```")
        await ticket_channel.send(
            f"{interaction.user.mention}",
            embed=embed,
            view=CloseButton()
        )

        embed_ephemeral = discord.Embed(
            title="Ticket Created",
            description=f"Ticket {ticket_channel.mention} created",
            color=discord.Color.green()
        )

        await interaction.followup.send(embed=embed_ephemeral, ephemeral=True)


class CloseButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Close", style=discord.ButtonStyle.gray, emoji="🔒")
    async def close_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Deleting this ticket in 5 seconds", ephemeral=True)
        await asyncio.sleep(5)
        await interaction.channel.delete()


@bot.command()
async def setup_ticket(ctx):
    embed = discord.Embed(
        title="Support",
        description="Please create a ticket if you require support with a bot-related issue, or have questions regarding this service.",
        color=discord.Color.green()
    )
    embed.set_image(url="https://media.discordapp.net/attachments/1382372081441968158/1397090672468562092/image_7.png")

    await ctx.send(embed=embed, view=TicketButton())


@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")


bot.run(TOKEN)
