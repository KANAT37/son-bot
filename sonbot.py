import os
import random

from aiohttp import request
import discord
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True # Mesajları okuyabilmesi için gerekli
bot = commands.Bot(command_prefix='.', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot {bot.user.name} olarak giriş yaptı!')



@bot.command()
async def selam(ctx):
    await ctx.send(f'Merhaba {ctx.author.mention}! Sana nasıl yardımcı olabilirim?')

@bot.command()
async def mem(ctx):
    with open('images/MEM.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def mem1(ctx):
    with open('images/MEM1.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def mem2(ctx):
    with open('images/MEM2.webp', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def memr(ctx):   
    img_name = random.choice(os.listdir('images')) 
    with open(f'images/{img_name}', 'rb') as f:
            picture = discord.File(f)    # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = request.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''duck komutunu çağırdığımızda, program ordek_resmi_urlsi_al fonksiyonunu çağırır.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def tahmin(ctx):
    number = random.randint(1, 10)
    
    await ctx.send("1 ile 10 arasında bir sayı tuttum. Tahmin et!")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        guess = await bot.wait_for("message", check=check, timeout=15)
        guess = int(guess.content)

        if guess == number:
            await ctx.send(f" Tebrikler {ctx.author.mention}! Doğru bildin! Sayı **{number}** idi.")
        else:
            await ctx.send(f"Yanlış! Benim tuttuğum sayı **{number}** idi.")
    
    except:
        await ctx.send(" Süren doldu! 15 saniye içinde cevap vermeliydin.")
@bot.command()
async def tkm(ctx, secim):
    secenekler = ["taş", "kağıt", "makas"]
    bot_secim = random.choice(secenekler)

    secim = secim.lower()

    if secim not in secenekler:
        await ctx.send("Lütfen **taş**, **kağıt** veya **makas** yaz.")
        return

    if secim == bot_secim:
        sonuc = " Berabere!"
    elif (secim == "taş" and bot_secim == "makas") or \
         (secim == "kağıt" and bot_secim == "taş") or \
         (secim == "makas" and bot_secim == "kağıt"):
        sonuc = " Sen kazandın!"
    else:
        sonuc = " Bot kazandı!"

    await ctx.send(f"Sen: **{secim}**\nBot: **{bot_secim}**\n{sonuc}")


bot.run('TOKEN')
