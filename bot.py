# ===============================
#      SUPER ZAADVANCEDOWANY BOT
# ===============================

import discord
from discord.ext import commands
import random

# -------------------------------
# Intents
# -------------------------------
intents = discord.Intents.default()
intents.members = True
intents.presences = True

# -------------------------------
# Tworzenie bota
# -------------------------------
bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------------------
# Zdarzenie po zalogowaniu
# -------------------------------
@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user}")
    print("Bot jest gotowy do pracy!")

# -------------------------------
# KOMENDY PODSTAWOWE
# -------------------------------

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
async def info(ctx):
    await ctx.send(f"Twój bot działa! Jestem {bot.user}")

@bot.command()
async def witaj(ctx):
    await ctx.send(f"Cześć {ctx.author.mention}! Miło Cię widzieć na serwerze 😊")

@bot.command()
async def dodaj(ctx, a: int, b: int):
    wynik = a + b
    await ctx.send(f"🧮 Wynik dodawania {a} + {b} = {wynik}")

# -------------------------------
# KOMENDA LOSOWYCH CYTATÓW
# -------------------------------
@bot.command()
async def cytat(ctx):
    cytaty = [
        "Nie rezygnuj nigdy z marzeń!",
        "Każdy dzień jest nową szansą.",
        "Praktyka czyni mistrza.",
        "Bądź sobą, wszyscy inni są już zajęci.",
        "Nie bój się próbować."
    ]
    await ctx.send(f"💬 {random.choice(cytaty)}")

# -------------------------------
# KOMENDA LOSOWYCH OBRAZKÓW / MEMÓW
# -------------------------------
@bot.command()
async def obrazek(ctx):
    obrazki = [
        "https://i.imgur.com/3G6QK3Z.jpg",
        "https://i.imgur.com/W3pQbQ9.jpg",
        "https://i.imgur.com/2X1jQ2H.jpg"
    ]
    await ctx.send(f"🖼️ {random.choice(obrazki)}")

# -------------------------------
# MINI-GRA: Zgadnij liczbę
# -------------------------------
@bot.command()
async def zgadnij(ctx):
    liczba = random.randint(1, 10)
    await ctx.send("🎲 Zgadnij liczbę od 1 do 10! Napisz ją w odpowiedzi.")

    def check(msg):
        return msg.author == ctx.author and msg.channel == ctx.channel

    try:
        odpowiedz = await bot.wait_for("message", check=check, timeout=20)
        if int(odpowiedz.content) == liczba:
            await ctx.send("🎉 Brawo! Zgadłeś liczbę!")
        else:
            await ctx.send(f"❌ Nie tym razem. Liczba to {liczba}. Spróbuj jeszcze raz!")
    except:
        await ctx.send(f"⏰ Czas minął! Liczba to {liczba}.")

# -------------------------------
# URUCHOMIENIE BOTA
# -------------------------------
bot.run("MTQyODc1NjkzNzM0ODA5MTk2NQ.GgXFn8.qtg-5-pEYYK5-nDmnOKCpIOEPvUhsq_BKGHtIE")
