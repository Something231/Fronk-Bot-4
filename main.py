import discord
from discord.ext import commands
from discord import app_commands
import random

intents = discord.Intents.all()

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Syncs global commands (can take up to 1 hour to propagate)
        await self.tree.sync()

bot = MyBot()

@bot.tree.command(name="colour_me", description="Colours you")
@app_commands.describe(hex_code="Hex Code: (e.g. #ffffff)")
async def colour_me(interaction: discord.Interaction, hex_code: str):
    guild = interaction.guild
    r = await guild.create_role(name=hex_code, color=discord.Color.from_str(hex_code), reason="Larp")
    await guild.edit_role_positions({r: interaction.guild.me.top_role.position})
    await interaction.user.add_roles(r)
    await interaction.response.send_message(f"Role {r} has been applied.")

@bot.tree.command(name="gork_suggest", description="Suggest a Gork feature")
@app_commands.describe(suggestion="Your suggestion")
async def gork_suggest(interaction: discord.Interaction, suggestion: str):
    try:
        with open("file.txt", "a") as file:
            file.write(suggestion + "\n")
        await interaction.response.send_message(f"Suggestion noted.")
    except:
        await interaction.response.send_message(f"Failed")

@bot.tree.command(name="add_slop", description="Suggest a Gork feature")
@app_commands.describe(suggestion="Your suggestion")
async def add_slop(interaction: discord.Interaction, suggestion: str):
    try:
        with open("slop.txt", "a") as file:
            file.write(suggestion + "\n")
        await interaction.response.send_message(f"Slop in draw")
        currslop = "The current slop are:" + "\n"
        with open("slop.txt", "r") as file:
            currslop = currslop + "\n".join(line.strip() for line in file)
        await interaction.followup.send(currslop)
    except:
        await interaction.response.send_message(f"Failed")

@bot.tree.command(name="clear_slop", description="Clear all slop in draw")
@app_commands.describe(a="sloppilled mfs smh")
async def clear_slop(interaction: discord.Interaction, a: str):
    try:
        with open("slop.txt", "w") as _:
            pass
        await interaction.response.send_message(f"Cleared.")
    except:
        await interaction.response.send_message(f"Failed")

@bot.tree.command(name="choose_slop", description="Choose slop to play")
@app_commands.describe()
async def choose_slop(interaction: discord.Interaction):
    try:
        with open("file.txt", "r") as file:
            lines = file.readlines()
        await interaction.response.send_message(f"Friendslop we will play is: {random.choice(lines)}")
    except:
        await interaction.response.send_message(f"Failed")

@bot.event
async def on_ready():
    print("Signed in as:")
    print(bot.user)

@bot.event
async def on_message(message):
    if message.content == "<@1275804904333639722>":
        await message.channel.send("https://tenor.com/view/bizarre-cute-ai-ai-gif-cute-dogbee-cute-beedog-gif-3161739695358671543")

bot.run()