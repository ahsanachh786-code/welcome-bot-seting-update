import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

# =========================================
# LOAD ENV
# =========================================
load_dotenv()

TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

WELCOME_CHANNEL_ID = int(os.getenv("WELCOME_CHANNEL_ID"))
CHAT_CHANNEL_ID = int(os.getenv("CHAT_CHANNEL_ID"))
BUY_CHANNEL_ID = int(os.getenv("BUY_CHANNEL_ID"))
RULES_CHANNEL_ID = int(os.getenv("RULES_CHANNEL_ID"))

# =========================================
# GIF / BANNER
# =========================================
WELCOME_MEDIA = "https://imagetourl.cloud/oize9vw6.gif"

# =========================================
# BOT SETUP
# =========================================
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# =========================================
# READY EVENT
# =========================================
@bot.event
async def on_ready():
    print(f"✅ Logged In As {bot.user}")

# =========================================
# MEMBER JOIN EVENT
# =========================================
@bot.event
async def on_member_join(member):

    channel = bot.get_channel(WELCOME_CHANNEL_ID)

    if channel is None:
        return

    chat_link = f"https://discord.com/channels/{GUILD_ID}/{CHAT_CHANNEL_ID}"
    buy_link = f"https://discord.com/channels/{GUILD_ID}/{BUY_CHANNEL_ID}"
    rules_link = f"https://discord.com/channels/{GUILD_ID}/{RULES_CHANNEL_ID}"

    embed = discord.Embed(
        title="✨ WELCOME TO AXB COMMUNITY ✨",
        description=(
            f"👋 **HEY {member.mention}**\n\n"
            f"💬 **Chat : [CLICK]({chat_link})**\n"
            f"🛒 **Store : [CLICK]({buy_link})**\n"
            f"📜 **Rules : [CLICK]({rules_link})**\n\n"
            "💎 PREMIUM PRODUCTS\n"
            "💎 TRUSTED COMMUNITY\n"
            "💎 FAST SUPPORT"
        ),
        color=0x9B59B6
    )

    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_image(url=WELCOME_MEDIA)
    embed.set_footer(text=f"Member #{member.guild.member_count}")

    await channel.send(embed=embed)

# =========================================
# PANEL COMMAND
# =========================================
@bot.command()
async def panel(ctx):

    if ctx.channel.id != WELCOME_CHANNEL_ID:
        await ctx.send("❌ Use this command in the welcome channel.")
        return

    chat_link = f"https://discord.com/channels/{GUILD_ID}/{CHAT_CHANNEL_ID}"
    buy_link = f"https://discord.com/channels/{GUILD_ID}/{BUY_CHANNEL_ID}"
    rules_link = f"https://discord.com/channels/{GUILD_ID}/{RULES_CHANNEL_ID}"

    embed = discord.Embed(
        title="✨ WELCOME TO AXB COMMUNITY ✨",
        description=(
            f"👋 **HEY {ctx.author.mention}**\n\n"
            f"💬 **Chat : [CLICK]({chat_link})**\n"
            f"🛒 **Store : [CLICK]({buy_link})**\n"
            f"📜 **Rules : [CLICK]({rules_link})**\n\n"
            "💎 PREMIUM PRODUCTS\n"
            "💎 TRUSTED COMMUNITY\n"
            "💎 FAST SUPPORT"
        ),
        color=0x9B59B6
    )

    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    embed.set_image(url=WELCOME_MEDIA)
    embed.set_footer(text="AXB COMMUNITY • PREMIUM SERVER")

    await ctx.send(embed=embed)

# =========================================
# RUN BOT
# =========================================
if not TOKEN:
    print("❌ TOKEN NOT FOUND")
else:
    bot.run(TOKEN)
