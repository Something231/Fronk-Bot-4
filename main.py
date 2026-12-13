import discord
from discord.ext import commands
from discord import app_commands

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

@bot.event
async def on_ready():
    print("Signed in as:")
    print(bot.user)

@bot.event
async def on_message(message):
    if message.content == "<@1275804904333639722>":
        await message.channel.send("https://tenor.com/view/bizarre-cute-ai-ai-gif-cute-dogbee-cute-beedog-gif-3161739695358671543")

bot.run()