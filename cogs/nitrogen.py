import discord
from discord import app_commands
from discord.ext import commands

class NitroView(discord.ui.View):
    def __init__(self):
        self.message = None
        super().__init__(timeout=300)
    @discord.ui.button(label="受け取る", style=discord.ButtonStyle.green, custom_id="nitro")
    async def nitro(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("https://klipy.com/gifs/never-gonna-give-you-up-4", ephemeral=True)
    async def on_timeout(self):
        for item in self.children:
            if isinstance(item, discord.ui.Button):
                item.disabled = True
        embed = discord.Embed(title="あなたにNitroが贈呈されています！", description="どうやら期限が切れたようです...", color=discord.Colour.fuchsia())
        if self.message is not None:
            await self.message.edit(embed=embed, view=self)
 
class NitroCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="nitrogen",description="ニトロギフトを送ります")
    @app_commands.checks.cooldown(2, 60, key=lambda interaction: interaction.user.id)
    async def nitrogen(self, interaction: discord.Interaction):
        embed = discord.Embed(title="あなたにNitroが贈呈されています！", description=f"{interaction.user}があなたたちにNitroを送りました！", color=discord.Colour.fuchsia())
        view=NitroView()
        await interaction.response.send_message(embed=embed, view=view)
        view.message = await interaction.original_response()
    @nitrogen.error
    async def nitrogen_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.CommandOnCooldown):
            embed = discord.Embed(title="実行に失敗しました", description=f"{error.retry_after}秒待機してください", color=discord.Colour.red())
            await interaction.response.send_message(embed=embed, ephemeral=True)

async def setup(bot):
    await bot.add_cog(NitroCog(bot))
