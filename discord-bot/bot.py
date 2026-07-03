import discord
from discord.ext import commands
import os
import random
import string

# ============================================
# التوكن من متغيرات البيئة (نظام Render)
# ============================================
TOKEN = os.environ.get('DISCORD_TOKEN')
if not TOKEN:
    print('❌ خطأ: ما لقيت التوكن! تأكد من إعداد متغير DISCORD_TOKEN في Render')
    exit()

# ============================================
# إعدادات البوت
# ============================================
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# ============================================
# دوال توليد اليوزرات
# ============================================
def generate_t5g():
    letters = string.ascii_lowercase
    return random.choice(letters) + random.choice(string.digits) + random.choice(letters)

def generate_t5_g():
    letters = string.ascii_lowercase
    return random.choice(letters) + random.choice(string.digits) + '.' + random.choice(letters)

def generate_t5gg():
    letters = string.ascii_lowercase
    return random.choice(letters) + random.choice(string.digits) + random.choice(letters) + random.choice(letters)

def generate_username(length=8):
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def check_whatsapp(username):
    # محاكاة التحقق - استبدلها بالتحقق الحقيقي لو عندك
    return random.choice([True, False])

# ============================================
# حدث تشغيل البوت
# ============================================
@bot.event
async def on_ready():
    print(f'✅ البوت شغال 24 ساعة!')
    print(f'📌 اسم البوت: {bot.user.name}')
    print(f'🆔 ID البوت: {bot.user.id}')
    print(f'📊 عدد السيرفرات: {len(bot.guilds)}')
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="T5G | !القائمة"))

# ============================================
# الأوامر
# ============================================
@bot.command(name='اختبار')
async def test(ctx):
    await ctx.send("✅ البوت شغال 100%!")

@bot.command(name='القائمة')
async def menu(ctx):
    embed = discord.Embed(
        title="🏠 القائمة الرئيسية - T5G Hunter",
        description="اختر الخدمة من الأزرار أدناه",
        color=discord.Color.blue()
    )
    embed.add_field(
        name="🎯 يوزرات واتساب",
        value="• ثلاثي (t5g)\n• شبه ثلاثي (t5.g)\n• رباعي (t5gg)",
        inline=True
    )
    embed.add_field(
        name="📌 خدمات أخرى",
        value="• 🎵 تيك توك\n• 👻 سناب شات\n• 💬 دسكورد",
        inline=True
    )
    embed.set_footer(text="T5G™ | جميع الحقوق محفوظة")
    await ctx.send(embed=embed)

@bot.command(name='ثلاثي')
async def t5g(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_t5g())
    await ctx.send(f"🔹 يوزرات ثلاثية:\n" + "\n".join([f"✅ `{u}`" for u in users]))

@bot.command(name='شبه_ثلاثي')
async def t5g_dot(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_t5_g())
    await ctx.send(f"🔸 يوزرات شبه ثلاثية:\n" + "\n".join([f"✅ `{u}`" for u in users]))

@bot.command(name='رباعي')
async def t5gg(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_t5gg())
    await ctx.send(f"🔹 يوزرات رباعية:\n" + "\n".join([f"✅ `{u}`" for u in users]))

@bot.command(name='تيك_توك')
async def tiktok(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_username(8))
    await ctx.send(f"🎵 يوزرات تيك توك:\n" + "\n".join([f"✅ `{u}`" for u in users]))

@bot.command(name='سناب')
async def snap(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_username(6))
    await ctx.send(f"👻 يوزرات سناب:\n" + "\n".join([f"✅ `{u}`" for u in users]))

@bot.command(name='دسكورد')
async def discord_users(ctx, count: int = 5):
    if count > 20:
        await ctx.send("❌ الحد الأقصى 20 يوزر")
        return
    users = []
    for i in range(count):
        users.append(generate_username(6) + f"#{random.randint(1000, 9999)}")
    await ctx.send(f"💬 يوزرات دسكورد:\n" + "\n".join([f"✅ `{u}`" for u in users]))

# ============================================
# تشغيل البوت
# ============================================
if __name__ == "__main__":
    try:
        bot.run(TOKEN)
    except Exception as e:
        print(f'❌ خطأ: {e}')