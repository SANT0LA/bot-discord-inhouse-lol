import discord
from discord.ext import commands
import sqlite3

# 1. Definimos a classe do Cog
class RankingCog(commands.Cog):
    # 2. O construtor __init__ é padrão para todo Cog
    def __init__(self, bot):
        self.bot = bot

    # 3. Movemos o comando !ranking para cá
    @commands.command()
    async def ranking(self, ctx):
        """Mostra o Top 10 do ranking."""
        conexao = sqlite3.connect('ranking.db')
        cursor = conexao.cursor()
        cursor.execute("SELECT nome, pontos, vitorias, derrotas FROM jogadores ORDER BY pontos DESC LIMIT 10")
        top_10 = cursor.fetchall()
        conexao.close()

        if not top_10:
            await ctx.send("O ranking ainda está vazio.")
            return

        embed = discord.Embed(title="🏆 Ranking de Jogadores 🏆", color=discord.Color.dark_orange())
        
        descricao = ""
        for i, (nome, pontos, vitorias, derrotas) in enumerate(top_10):
            medalhas = {0: '🥇', 1: '🥈', 2: '🥉'}
            posicao = medalhas.get(i, f'**{i+1}º**')
            descricao += f"{posicao} **{nome}** - `{pontos} pontos` (V:{vitorias}/D:{derrotas})\n"
            
        embed.description = descricao
        await ctx.send(embed=embed)

    # 4. Movemos o comando !perfil para cá
    @commands.command()
    async def perfil(self, ctx, membro: discord.Member = None):
        """Mostra os pontos e histórico de um jogador. Ex: !perfil @usuario"""
        if membro is None:
            membro = ctx.author

        conexao = sqlite3.connect('ranking.db')
        cursor = conexao.cursor()
        cursor.execute("SELECT pontos, vitorias, derrotas FROM jogadores WHERE id_discord = ?", (membro.id,))
        dados = cursor.fetchone()
        conexao.close()

        if dados is None:
            await ctx.send(f"O jogador {membro.mention} ainda não está no ranking.")
            return
            
        pontos, vitorias, derrotas = dados
        total_partidas = vitorias + derrotas
        win_rate = (vitorias / total_partidas * 100) if total_partidas > 0 else 0

        embed = discord.Embed(title=f"📊 Perfil de {membro.name}", color=membro.color)
        embed.set_thumbnail(url=membro.avatar.url)
        embed.add_field(name="Pontos", value=f"`{pontos}`", inline=True)
        embed.add_field(name="Vitórias", value=f"`{vitorias}`", inline=True)
        embed.add_field(name="Derrotas", value=f"`{derrotas}`", inline=True)
        embed.add_field(name="Total de Partidas", value=f"`{total_partidas}`", inline=True)
        embed.add_field(name="Taxa de Vitória", value=f"`{win_rate:.1f}%`", inline=True)
        
        await ctx.send(embed=embed)


# 5. Adicionamos a função setup OBRIGATÓRIA no final do arquivo
async def setup(bot):
    await bot.add_cog(RankingCog(bot))