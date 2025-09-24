import discord
from discord.ext import commands

class UtilityCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Define o comando principal como 'ajuda' e adiciona 'comandos' como um atalho (alias)
    @commands.command(name='ajuda', aliases=['comandos'])
    async def help_command(self, ctx):
        """Mostra esta mensagem de ajuda com todos os comandos."""

        # Usamos discord.Embed para criar uma mensagem com formatação rica
        embed = discord.Embed(
            title="Ajuda - Lista de Comandos do Bot",
            description="Aqui estão todos os comandos disponíveis para organizar as partidas.",
            color=discord.Color.blurple()  # Cor da barra lateral do embed
        )

        # 1. Adiciona o campo para os comandos de Jogadores
        embed.add_field(
            name="📋 Comandos para Jogadores",
            value="`!partida` ou `!entrar` - Entra na fila para a próxima partida.\n"
                  "`!sair` - Sai da fila atual.\n"
                  "`!fila` - Mostra quem está na fila.\n"
                  "`!ranking` - Exibe o Top 10 do servidor.\n"
                  "`!perfil [@usuário]` - Mostra suas estatísticas ou de outro jogador.",
            inline=False  # O 'False' faz com que este campo ocupe a largura inteira
        )

        # 2. Adiciona o campo para os comandos de Administração
        embed.add_field(
            name="👑 Comandos de Administração",
            value="`!iniciar` - Começa a partida com 10 jogadores na fila.\n"
                  "`!vitoria <azul/vermelho>` - Registra a vitória do time especificado.",
            inline=False
        )
        
        embed.set_footer(text="Bot de Matchmaking | Feito com discord.py")

        # Envia a mensagem de embed para o canal onde o comando foi chamado
        await ctx.send(embed=embed)


# Função setup obrigatória para carregar o Cog
async def setup(bot):
    await bot.add_cog(UtilityCog(bot))