import discord
from discord.ext import commands
import os
from logic import download_images

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    prompt = message.content
    file_path = download_images(prompt)

    with open("generated_image.jpg", "rb") as photo:
        await message.channel.send(file=discord.File(photo, "generated_image.jpg"))

bot.run("BYOK")
