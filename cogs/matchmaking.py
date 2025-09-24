import discord
from discord.ext import commands
import sqlite3

# Um Cog é uma classe que herda de commands.Cog
class MatchmakingCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        # As variáveis que antes eram globais agora pertencem à instância do Cog
        self.fila_de_jogadores = []
        self.partida_atual = {
            "em_andamento": False,
            "time_azul": [],
            "time_vermelho": []
        }

    # Função auxiliar para registrar jogador (não é um comando)
    def registrar_jogador_se_nao_existir(self, autor):
        conexao = sqlite3.connect('ranking.db')
        cursor = conexao.cursor()
        cursor.execute("SELECT id_discord FROM jogadores WHERE id_discord = ?", (autor.id,))
        if cursor.fetchone() is None:
            cursor.execute("INSERT INTO jogadores (id_discord, nome) VALUES (?, ?)", (autor.id, autor.name))
            print(f"Jogador {autor.name} registrado no banco de dados.")
        conexao.commit()
        conexao.close()

    # Note que agora usamos @commands.command() ao invés de @bot.command()
    # E todo método de comando precisa receber 'self' como primeiro argumento
    @commands.command(aliases=['entrar'])
    async def partida(self, ctx):
        """Entra na fila para a próxima partida."""
        autor_id = ctx.author.id
        
        if self.partida_atual["em_andamento"]:
            await ctx.send("Uma partida já está em andamento. Aguarde o final para entrar na fila.")
            return

        if autor_id in self.fila_de_jogadores:
            await ctx.send(f'{ctx.author.mention}, você já está na fila!')
        elif len(self.fila_de_jogadores) >= 10:
            await ctx.send('A fila já está cheia (10/10).')
        else:
            self.registrar_jogador_se_nao_existir(ctx.author)
            self.fila_de_jogadores.append(autor_id)
            await ctx.send(f'{ctx.author.mention} entrou na fila! ({len(self.fila_de_jogadores)}/10)')

    @commands.command()
    async def sair(self, ctx):
        """Sai da fila da partida."""
        autor_id = ctx.author.id
        if autor_id in self.fila_de_jogadores:
            self.fila_de_jogadores.remove(autor_id)
            await ctx.send(f'{ctx.author.mention} saiu da fila. ({len(self.fila_de_jogadores)}/10)')
        else:
            await ctx.send(f'{ctx.author.mention}, você não está na fila.')

    @commands.command()
    async def fila(self, ctx):
        """Mostra os jogadores na fila atual."""
        if not self.fila_de_jogadores:
            await ctx.send('A fila está vazia.')
            return

        nomes_na_fila = []
        for player_id in self.fila_de_jogadores:
            usuario = await self.bot.fetch_user(player_id)
            nomes_na_fila.append(usuario.name)
        
        mensagem_fila = "Jogadores na fila:\n- " + "\n- ".join(nomes_na_fila)
        mensagem_fila += f"\n\nTotal: ({len(self.fila_de_jogadores)}/10)"
        await ctx.send(mensagem_fila)
        
    @commands.command()
    @commands.has_permissions(administrator=True)
    async def iniciar(self, ctx):
        """Inicia a partida com 10 jogadores, balanceando os times."""
        # A lógica do comando é a mesma, mas agora usamos 'self' para acessar as variáveis
        # ... (código do comando !iniciar, mas usando self.fila_de_jogadores e self.partida_atual)
        if self.partida_atual["em_andamento"]:
            await ctx.send("Uma partida já está em andamento!")
            return
            
        if len(self.fila_de_jogadores) != 10:
            await ctx.send(f'São necessários 10 jogadores para iniciar. Atualmente na fila: {len(self.fila_de_jogadores)}.')
            return

        # ... (resto do código do !iniciar igual ao anterior)
        # O importante é trocar 'fila_de_jogadores' por 'self.fila_de_jogadores'
        # e 'partida_atual' por 'self.partida_atual'

        # Exemplo:
        self.partida_atual["em_andamento"] = True
        # ...
        self.fila_de_jogadores.clear()
        # ... (resto do código)


# Esta função setup é ESSENCIAL. É como o discord.py carrega o Cog.
async def setup(bot):
    await bot.add_cog(MatchmakingCog(bot))