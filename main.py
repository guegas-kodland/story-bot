
import requests
import asyncio
import discord
from discord.ext import commands
import pyttsx3
from googletrans import Translator

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!'
    'Digite "!ajuda" para ver meus comandos!')

@bot.command()
async def heh(ctx, count_heh):
    await ctx.send("he" * count_heh)

def get_fact():
    base_url = f"https://uselessfacts.jsph.pl/api/v2/facts/random"
    response = requests.get(base_url)
    if response.status_code == 200:
        return response.json().get("text")
    else:
        return "Eu não consegui achar uma curiosidade."

def translate(text: str) -> str:
    translator = Translator()
    translated = translator.translate(text, dest='pt')
    return translated

def speak(text: str):
    engine_local = pyttsx3.init()
    engine_local.setProperty("rate", 125)
    engine_local.say(text)
    engine_local.runAndWait()

    del engine_local

@bot.command()
async def curiosidade(ctx):
    fact_text = get_fact()
    translated_text = translate(fact_text)
    await ctx.send(f"Aqui está uma curiosidade:\n{translated_text.text}")
    await asyncio.to_thread(speak, f"Aqui está uma curiosidade: {translated_text.text}")

bot.run("secret")