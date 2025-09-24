# Bot de Matchmaking para Discord

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![discord.py](https://img.shields.io/badge/discord.py-2.3.2-7289DA?style=for-the-badge&logo=discord)

Um bot completo para Discord focado em organizar partidas personalizadas (5v5), como in-houses de League of Legends, de forma automatizada. O bot gerencia uma fila de jogadores, cria times balanceados com base em um sistema de pontos (Elo), move os jogadores para canais de voz e registra os resultados para manter um ranking persistente.

## ✨ Funcionalidades

* **Fila de Partidas:** Sistema para 10 jogadores entrarem e saírem de uma fila.
* **Balanceamento Automático:** Ao iniciar, o bot divide os 10 jogadores em dois times com a menor diferença de pontos possível.
* **Gerenciamento de Canais de Voz:** Move automaticamente os jogadores para os canais de voz "Azul" e "Vermelho" quando a partida começa.
* **Sistema de Ranking:** Pontos, vitórias e derrotas são salvos em um banco de dados SQLite.
* **Perfil de Jogador:** Qualquer usuário pode consultar suas estatísticas ou as de outro membro.
* **Seguro:** Utiliza variáveis de ambiente para proteger o token do bot, seguindo as melhores práticas.

## 🤖 Comandos do Bot

### Comandos para Jogadores
| Comando | Alias | Descrição |
| :--- | :--- | :--- |
| `!partida` | `!entrar` | Coloca você na fila para a próxima partida. |
| `!sair` | | Remove você da fila atual. |
| `!fila` | | Mostra a lista de jogadores na fila. |
| `!ranking` | | Exibe o Top 10 do servidor. |
| `!perfil [@usuário]` | | Mostra suas estatísticas ou de outro jogador. |
| `!ajuda` | `!comandos` | Mostra esta mensagem com todos os comandos. |

### Comandos de Administração
| Comando | Argumentos | Descrição |
| :--- | :--- | :--- |
| `!iniciar` | | Inicia a partida com 10 jogadores, balanceia e move os times. |
| `!vitoria` | `azul` ou `vermelho` | Registra a vitória do time especificado e atualiza os pontos. |

## 🛠️ Tecnologias Utilizadas

* [Python 3.8+](https://www.python.org/)
* [discord.py](https://discordpy.readthedocs.io/en/stable/) - Biblioteca para interagir com a API do Discord.
* [sqlite3](https://docs.python.org/3/library/sqlite3.html) - Banco de dados local para persistência de dados.
* [python-dotenv](https://pypi.org/project/python-dotenv/) - Para carregar variáveis de ambiente e proteger o token.

## 🚀 Como Rodar o Projeto

Siga os passos abaixo para hospedar e executar o bot por conta própria.

### Pré-requisitos
* **Python 3.8 ou superior** instalado.
* Uma **conta de Bot no Discord** e o respectivo **Token**. Você pode criar um no [Portal de Desenvolvedores do Discord](https://discord.com/developers/applications).
* **Git** instalado na sua máquina.

### Passos para Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SANT0LA/bot-discord-inhouse-lol.git](https://github.com/SANT0LA/bot-discord-inhouse-lol.git)
    cd bot-discord-inhouse-lol
    ```

2.  **(Recomendado) Crie e ative um ambiente virtual:**
    ```bash
    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    Crie um arquivo chamado `requirements.txt` com o seguinte conteúdo:
    ```txt
    discord.py
    python-dotenv
    ```
    Em seguida, instale-o com o pip:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure as variáveis de ambiente:**
    Crie um arquivo chamado `.env` na raiz do projeto e adicione o token do seu bot:
    ```
    DISCORD_TOKEN="COLE_SEU_TOKEN_AQUI"
    ```

5.  **Configure seu servidor do Discord:**
    Certifique-se de que existem dois canais de voz no seu servidor com os nomes exatos:
    * `Azul`
    * `Vermelho`

6.  **Inicie o bot:**
    ```bash
    python main.py
    ```

O terminal deverá mostrar as mensagens de que o bot foi conectado e os Cogs foram carregados.

---

Desenvolvido por **[SANT0LA](https://github.com/SANT0LA)**.