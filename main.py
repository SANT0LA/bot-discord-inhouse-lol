import discord
from discord.ext import commands
import os 
import sqlite3
import asyncio
from dotenv import load_dotenv 

load_dotenv()

# --- CONFIGURAÇÃO INICIAL ---
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# --- BANCO DE DADOS ---
def inicializar_banco():
    conexao = sqlite3.connect('ranking.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jogadores (
            id_discord INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            pontos INTEGER DEFAULT 1000,
            vitorias INTEGER DEFAULT 0,
            derrotas INTEGER DEFAULT 0
        )
    ''')
    conexao.commit()
    conexao.close()

# --- FUNÇÃO PRINCIPAL PARA RODAR O BOT ---
async def main():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            await bot.load_extension(f'cogs.{filename[:-3]}')
            print(f'Cog {filename} carregado.')

    # Carrega o token do arquivo .env de forma segura
    TOKEN = os.getenv('DISCORD_TOKEN') ### MUDANÇA ###
    if TOKEN is None:
        print("ERRO: O token do Discord não foi encontrado. Verifique seu arquivo .env")
        return
        
    await bot.start(TOKEN)

# --- EVENTOS DO BOT ---
@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user.name}!')
    inicializar_banco()
    print('Banco de dados inicializado.')
    print('------')

if __name__ == '__main__':
    asyncio.run(main())