import discord
import asyncio
import libsql

@commands.Cog.listener()
async def on_interaction(self, interaction: discord.Interaction):
    conn = libsql.connect(database=os.getenv("DATABASE_URL"), auth_token=os.getenv("TURSO_AUTH_TOKEN"))
    if interaction.type != discord.InteractionType.component:
        return
    else:
        if interaction.data.get("custom_id") != "nomal":
            return
        else:
            result = conn.execute("SELECT role_id FROM verify_panels WHERE message_id = ?",(interaction.message.id))
            row = result.fectchone()
            role = interaction.guild.get_role(int(row[0]))

class NomalView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="認証する", style=discord.ButtonStyle.green, custom_id="nomal")
    async def nomal(self, interaction: discord.Interaction, button: discord.ui.Button):
        try:
            if role in interaction.user.roles:
                embed = discord.Embed(title="❌エラー", description="認証に失敗しました: 既に認証済みです", color=discord.Color.red())
                await interaction.response.send_message(embed=embed, ephemeral=True)
            else:
                await interaction.user.add_roles(role, reason="Zaltro即時認証")
                embed = discord.Embed(title="", description="✅認証しました", color=discord.Color.green())
                await interaction.response.send_message(embed=embed, ephemeral=True)
        except discord.Forbidden:
            embed = discord.Embed(title="❌エラー", description="認証に失敗しました: BOTに適切な権限がないかロールがBOTよりも上にあります", color=discord.Color.red())
            await interaction.response.send_message(embed=embed, ephemeral=True)
