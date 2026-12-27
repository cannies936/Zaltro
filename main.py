import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv
from module.verify import calc, image, nomal
INITIAL_EXTENSIONS = [
    'cogs.ban',
    'cogs.kick',
    'cogs.unban',
    'cogs.timeout',
    'cogs.untimeout',
    'cogs.dice',
    'cogs.supurite',
    'cogs.purge',
    'cogs.nitrogen',
    'cogs.userinfo',
    'cogs.serverinfo',
    'cogs.verify',
    'cogs.honeypot',
    'cogs.admin',
    'cogs.disable_apps'
]

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.presences = True

class Zaltro(commands.Bot):
    async def setup_hook(self):
        for cog in INITIAL_EXTENSIONS:
            await self.load_extension(cog)
        await self.tree.sync()
        
    async def on_ready(self):
        print(f"{self.user}としてログインしました(ID:{self.user.id})")
        self.add_view(nomal.NomalView())
        self.add_view(image.ImageView())
        self.add_view(calc.CalcModal())

bot = Zaltro(command_prefix='/', intents=intents)
load_dotenv()
if __name__ == '__main__':
    # 環境変数からトークンを取得
    token = os.getenv('DISCORD_BOT_TOKEN')
    if token:
        bot.run(token)
    else:
        print("❌ DISCORD_BOT_TOKENが設定されていません")
        print("環境変数にDiscordボットのトークンを設定してください")
