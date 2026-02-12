import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.guilds = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")

@bot.command(name="active")
@commands.has_permissions(administrator=True)
async def active(ctx):
    guild = ctx.guild

    await ctx.send("⚠️ Activando protocolo...")

    for channel in guild.text_channels:
        try:
            await channel.send("👋 Este servidor se despide. Gracias por todo.")
            await asyncio.sleep(2)
            await channel.delete(reason="Comando !active ejecutado")
        except Exception as e:
            print(f"No se pudo borrar {channel.name}: {e}")

import os
bot.run(os.getenv("TOKEN"))