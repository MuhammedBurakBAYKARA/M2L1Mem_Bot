import discord
import random
import os
from discord.ext import commands
from config import TOKEN

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in us. {bot.user}')


@bot.command()
async def mem(ctx):
    try:
        file_path = "images/mem.png"
        with open(file_path, 'rb') as f:
            picture = discord.file(f)
        await ctx.send(file=picture)
    except:
        print("Aranılan resme ulaşılamadı.")



@bot.command()
async def random_mem(ctx):

    try:
        img_name = random.choice(os.listdir('images'))
        with open(f'images/{img_name}', 'rb') as f:
            picture = discord.file(f)
        await ctx.send(file=picture)
    except:
        print("Aranılan resme ulaşılamadı.")

        

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''duck komutunu çağırdığımızda, program ordek_resmi_urlsi_al fonksiyonunu çağırır.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)


bot.run(TOKEN)