import discord
from discord.ext import commands
import sqlite3

class ResultsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(administrator=True)
    async def vitoria(self, ctx, time_vencedor: str):
        """Registra a vitória de um time. Use: !vitoria azul ou !vitoria vermelho"""
        time_vencedor = time_vencedor.lower()

        # 1. Pegamos a instância do nosso outro Cog!
        # O nome 'MatchmakingCog' deve ser EXATAMENTE o nome da classe no outro arquivo.
        matchmaking_cog = self.bot.get_cog('MatchmakingCog')

        # Verificação de segurança
        if not matchmaking_cog:
            await ctx.send("ERRO CRÍTICO: O módulo de matchmaking não está carregado.")
            return

        # 2. Agora, acessamos as variáveis de estado através da instância que pegamos
        if not matchmaking_cog.partida_atual["em_andamento"]:
            await ctx.send("Nenhuma partida em andamento para registrar o resultado.")
            return
        
        if time_vencedor not in ['azul', 'vermelho']:
            await ctx.send("Time inválido. Use 'azul' ou 'vermelho'.")
            return

        if time_vencedor == 'azul':
            vencedores = matchmaking_cog.partida_atual["time_azul"]
            perdedores = matchmaking_cog.partida_atual["time_vermelho"]
            cor_embed = discord.Color.blue()
            nome_time_vencedor = "🔵 Time Azul"
        else: # vermelho
            vencedores = matchmaking_cog.partida_atual["time_vermelho"]
            perdedores = matchmaking_cog.partida_atual["time_azul"]
            cor_embed = discord.Color.red()
            nome_time_vencedor = "🔴 Time Vermelho"

        # A lógica de atualizar o banco de dados continua a mesma
        conexao = sqlite3.connect('ranking.db')
        cursor = conexao.cursor()
        pontos_ganhos = 15
        pontos_perdidos = 10

        for player_id in vencedores:
            cursor.execute("UPDATE jogadores SET pontos = pontos + ?, vitorias = vitorias + 1 WHERE id_discord = ?", (pontos_ganhos, player_id))
        
        for player_id in perdedores:
            cursor.execute("UPDATE jogadores SET pontos = pontos - ?, derrotas = derrotas + 1 WHERE id_discord = ?", (pontos_perdidos, player_id))
        
        conexao.commit()
        conexao.close()
        
        # 3. IMPORTANTE: Resetamos o estado da partida no outro Cog!
        matchmaking_cog.partida_atual["em_andamento"] = False
        matchmaking_cog.partida_atual["time_azul"].clear()
        matchmaking_cog.partida_atual["time_vermelho"].clear()

        embed = discord.Embed(
            title=f"🎉 Vitória do {nome_time_vencedor}! 🎉",
            description=f"Os jogadores do time vencedor ganharam {pontos_ganhos} pontos.\nOs jogadores do time perdedor perderam {pontos_perdidos} pontos.",
            color=cor_embed
        )
        await ctx.send(embed=embed)

# Função setup obrigatória
async def setup(bot):
    await bot.add_cog(ResultsCog(bot))