import discord
from discord.ext import commands
import asyncio
from discord import app_commands
import libsql
import os
from typing import Literal
from module.verify import nomal, calc, image

class VerifyCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @app_commands.command(name="verify",description="認証パネルを作成し、認証形式を設定します")
    @app_commands.describe(type="認証形式", role="認証ロール")
    @app_commands.checks.has_permissions(administrator=True)
    @app_commands.checks.bot_has_permissions(manage_roles=True)
    async def verify(self, interaction: discord.Interaction, type: Literal["通常", "計算", "画像"], role: discord.Role):
        result_embed = discord.Embed(title="✅", description="パネルが送信されました")
        embed = discord.Embed(title="Zaltro認証パネル", description=f"このサーバーのアクセスはZaltroによって制限されています。\n**認証**というボタンを押して認証してください", color=0x2AC11C)
        conn = libsql.connect(database=os.getenv("DATABASE_URL"), auth_token=os.getenv("TURSO_AUTH_TOKEN"))
        conn.execute("""CREATE TABLE IF NOT EXISTS verify_panels(message_id TEXT PRIMARY KEY, role_id TEXT NOT NULL)""")
        if type == "通常":
            view = nomal.NomalView(role)
            await interaction.response.send_message(embed=result_embed, ephemeral=True)
            message = await interaction.channel.send(embed=embed, view=view)
        elif type == "計算":
            view = calc.CalcView(role)
            await interaction.response.send_message(embed=result_embed, ephemeral=True)
            message = await interaction.channel.send(embed=embed, view=view)
        elif type == "画像":
            view = image.ImageView(role)
            await interaction.response.send_message(embed=result_embed, ephemeral=True)
            message = await interaction.channel.send(embed=embed, view=view)
        conn.execute("""INSERT INTO verify_panels(message_id, role_id) VALUES(?, ?)""", (message.id, role.id))
        conn.commit()
        conn.close()
    @verify.error
    async def verify_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.MissingPermissions):
            embed = discord.Embed(title="実行に失敗しました", description="あなたには以下の権限が不足しています:管理者", color=discord.Colour.red())
            await interaction.response.send_message(embed=embed, ephemeral=True)
        elif isinstance(error, app_commands.BotMissingPermissions):
            embed = discord.Embed(title="実行に失敗しました", description="Botには以下の権限が不足しています:ロールを管理", color=discord.Colour.red())
            await interaction.response.send_message(embed=embed, ephemeral=True)

async def setup(bot: commands.Bot):
    await bot.add_cog(VerifyCog(bot))
