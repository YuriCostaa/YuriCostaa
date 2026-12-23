"""Gera os paineis SVG do README do perfil (tema escuro e claro).

Uso: python scripts/gerar_svgs.py   (gera tudo em assets/)
"""
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

# Paleta: violeta + rosa sobre grafite arroxeado, com verde-menta de apoio.
TEMAS = {
    "dark": dict(
        bg0="#0E0B16", bg1="#171226", borda="#2A2140", card="#1A1529", card_borda="#2F2549",
        chip="#1D1730", chip_borda="#33285050", texto="#F5F3FF", suave="#A9A3C2", seta="#6E6690",
        p1="#A78BFA", p2="#F472B6", p3="#34D399", glow_op="0.20",
    ),
    "light": dict(
        bg0="#FFFFFF", bg1="#F6F3FF", borda="#E4DCF7", card="#FFFFFF", card_borda="#E2D9F6",
        chip="#F4F0FF", chip_borda="#DED3FA", texto="#1C1730", suave="#5D5675", seta="#A59CC4",
        p1="#7C3AED", p2="#DB2777", p3="#059669", glow_op="0.10",
    ),
}


def t(x):
    return escape(x)


def fundo(w, h, c, gid):
    return f'''  <defs>
    <linearGradient id="{gid}bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{c['bg0']}"/>
      <stop offset="100%" stop-color="{c['bg1']}"/>
    </linearGradient>
    <linearGradient id="{gid}linha" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c['p1']}" stop-opacity="0.95"/>
      <stop offset="50%" stop-color="{c['p2']}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="{c['p2']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{gid}glow" cx="90%" cy="8%" r="60%">
      <stop offset="0%" stop-color="{c['p2']}" stop-opacity="{c['glow_op']}"/>
      <stop offset="100%" stop-color="{c['p2']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{gid}glow2" cx="5%" cy="100%" r="55%">
      <stop offset="0%" stop-color="{c['p1']}" stop-opacity="{c['glow_op']}"/>
      <stop offset="100%" stop-color="{c['p1']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#{gid}bg)" stroke="{c['borda']}" stroke-width="1"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#{gid}glow)"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#{gid}glow2)"/>
  <rect x="24" y="1" width="{min(440, w-48)}" height="2" rx="1" fill="url(#{gid}linha)"/>
'''


def largura(texto, tam):
    return len(texto) * tam * 0.56


# ---------------------------------------------------------------- HERO
def hero(c):
    w, h = 880, 208
    chips = [
        ("First Decision · Estagiário de Migração de Dados", c["p1"]),
        ("Engenharia de Software · UCB (7º sem)", c["p2"]),
        ("Brasília, DF", c["p3"]),
    ]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Yuri Campos">']
    out.append(fundo(w, h, c, "h"))
    out.append(f'  <text x="36" y="46" fill="{c["p1"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.4">DADOS &amp; ETL  ·  BACK-END JAVA  ·  AUTOMAÇÃO &amp; CLOUD</text>')
    out.append(f'  <text x="36" y="88" fill="{c["texto"]}" font-family="{SANS}" font-size="31" font-weight="700" letter-spacing="-0.5">Yuri Campos</text>')
    out.append(f'  <text x="36" y="120" fill="{c["suave"]}" font-family="{SANS}" font-size="14.5">{t("Estudante do 7º semestre de Engenharia de Software na UCB, com experiência em dados e back-end.")}</text>')
    x = 36
    for txt, cor in chips:
        cw = int(largura(txt, 12) + 44)
        out.append(f'''  <g transform="translate({x}, 148)">
    <rect width="{cw}" height="32" rx="8" fill="{c['chip']}" stroke="{c['card_borda']}" stroke-width="1"/>
    <circle cx="15" cy="16" r="3.5" fill="{cor}"/>
    <text x="27" y="20" fill="{c['texto']}" font-family="{SANS}" font-size="12" font-weight="500">{t(txt)}</text>
  </g>''')
        x += cw + 12
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------- PIPELINES
LINHAS = [
    ("PIPELINE DE MIGRAÇÃO DE DADOS (SAP DATA SERVICES / PENTAHO)", "p1", [
        ("01 · EXTRAÇÃO", "Sistema de Origem"),
        ("02 · RELEVÂNCIA", "Regras de Relevância"),
        ("03 · TRANSFORMAÇÃO", "Jobs ETL BODS & PDI"),
        ("04 · VALIDAÇÃO", "Tabelas de Check"),
        ("05 · RECONCILIAÇÃO", "Origem x Destino SQL"),
    ]),
    ("ROTEAMENTO MULTI-MODELO NO CLAUDE CODE (YZZYAGENTAI)", "p2", [
        ("01 · TAREFA", "Hooks & Servidor MCP"),
        ("02 · ROTEAMENTO", "Modelo por Tarefa"),
        ("03 · DELEGAÇÃO", "Gemini via Antigravity"),
        ("04 · FAILOVER", "Troca por Cota"),
        ("05 · REVISÃO", "Opus & Economia"),
    ]),
]


def pipelines(c):
    w, h = 880, 258
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Arquitetura de trabalho">']
    out.append(fundo(w, h, c, "p"))
    for i, (titulo, cor_k, etapas) in enumerate(LINHAS):
        cor = c[cor_k]
        y0 = 30 + i * 124
        if i:
            out.append(f'  <line x1="32" y1="{y0 - 22}" x2="848" y2="{y0 - 22}" stroke="{c["borda"]}" stroke-width="1"/>')
        out.append(f'  <circle cx="38" cy="{y0}" r="3.5" fill="{cor}"/>')
        out.append(f'  <text x="50" y="{y0 + 4}" fill="{c["texto"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.1">{t(titulo)}</text>')
        for j, (rot, desc) in enumerate(etapas):
            x = 32 + j * 166
            y = y0 + 16
            out.append(f'''  <g transform="translate({x}, {y})">
    <rect width="152" height="64" rx="10" fill="{c['card']}" stroke="{c['card_borda']}" stroke-width="1"/>
    <rect width="3" height="64" rx="1.5" fill="{cor}" opacity="0.9"/>
    <text x="13" y="25" fill="{cor}" font-family="{MONO}" font-size="10.5" font-weight="600">{t(rot)}</text>
    <text x="13" y="45" fill="{c['texto']}" font-family="{SANS}" font-size="12" font-weight="500">{t(desc)}</text>
  </g>''')
            if j < 4:
                ay = y + 32
                ax = x + 154
                out.append(f'  <line x1="{ax}" y1="{ay}" x2="{ax + 9}" y2="{ay}" stroke="{c["seta"]}" stroke-width="1.4"/><polyline points="{ax + 6},{ay - 3} {ax + 9},{ay} {ax + 6},{ay + 3}" fill="none" stroke="{c["seta"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append("</svg>")
    return "\n".join(out)


# ----------------------------------------------------------- PROJETOS
PROJETOS = [
    ("memoria-ia", "memoria-ia", "Memória local-first e open source para conversas de IA: importa do Claude Code, Antigravity e Muse, busca full-text e deixa qualquer IA em qualquer PC continuar de onde parou. Servidor MCP próprio, extensão de Chrome e mascaramento de segredos", ["Node.js 22", "MCP", "SQLite FTS5", "Chrome"]),
    ("traduzai", "TraduzAí", "Tradutor para Discord em tempo real: mensagens, bots e botões aparecem em português, com Mostrar original, e o que você escreve sai no idioma escolhido. Plugin BetterDiscord e userscript, com demonstração no navegador", ["JavaScript", "BetterDiscord", "Tampermonkey"]),
    ("yzzy-scan", "yzzy-scan", "Recon defensivo que orquestra naabu, katana e nuclei, com dashboard dark dos achados e carga em DuckDB via dlt. Só roda com autorização do alvo", ["Python", "nuclei", "DuckDB", "dlt"]),
    ("yzzyagentai", "YzzyAgentAI", "Plugin para o Claude Code que manda tarefas simples para o Gemini (Antigravity CLI) e deixa o Claude Opus para planejar e revisar, escolhendo o modelo pela tarefa e pela cota restante para economizar tokens. Servidor MCP, hooks, failover por cota e registro da economia", ["TypeScript", "Node.js", "MCP"]),
    ("etl", "ETL de Migração de Clientes", "Pipeline de migração de cadastro com regras de relevância, transformação, validação por tabelas de check e reconciliação origem x destino (dados fictícios)", ["Python", "SQL", "SQLite", "pytest"]),
    ("lolleve", "LolLeve", "App de desktop para League of Legends que aceita a partida e importa runas, feitiços e build, calculados a partir de partidas de Challenger e Grão-Mestre (APIs oficiais da Riot)", ["C#", ".NET 10", "Windows Forms"]),
    ("robo", "Robô de Relatório de Vendas", "RPA que faz login num portal, baixa a planilha do mês, gera o relatório e envia por Telegram ou webhook, com códigos de saída por tipo de falha", ["Python", "Playwright", "openpyxl"]),
    ("agua-api", "Monitoramento de Consumo de Água (API)", "API REST com autenticação JWT para registro e consulta de leituras de hidrômetros, com dashboard web", ["Java 17", "Spring Boot", "Spring Security", "JPA", "MySQL"]),
    ("binder", "Binder Pokémon TCG", "App web para acompanhar uma coleção de cartas, com filtros, progresso e PDF das cartas faltantes", ["HTML", "CSS", "JavaScript"]),
    ("agua-db", "Monitoramento de Água (Banco de Dados)", "Modelagem e scripts SQL (DDL e DML) do banco do sistema de monitoramento", ["MySQL"]),
    ("grasp", "GRASP", "Sistema de pedidos de lanchonete aplicando os padrões GRASP Controller e Creator", ["Java"]),
]


def quebrar(texto, max_chars):
    linhas, atual = [], ""
    for palavra in texto.split():
        if len(atual) + len(palavra) + 1 > max_chars and atual:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    if atual:
        linhas.append(atual)
    return linhas


def card(c, idx, nome, desc, stack):
    w, h = 436, 210
    cor = c["p1"] if idx % 2 == 0 else c["p2"]
    gid = f"c{idx}"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{t(nome)}">']
    out.append(fundo(w, h, c, gid).replace(f'width="{min(440, w - 48)}"', 'width="220"'))
    out.append(f'  <text x="24" y="38" fill="{cor}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">PROJETO {idx + 1:02d}</text>')
    out.append(f'  <text x="24" y="64" fill="{c["texto"]}" font-family="{SANS}" font-size="17" font-weight="700" letter-spacing="-0.2">{t(nome)}</text>')
    out.append(f'  <text x="{w - 24}" y="38" text-anchor="end" fill="{c["seta"]}" font-family="{SANS}" font-size="14">↗</text>')
    for k, linha in enumerate(quebrar(desc, 66)[:5]):
        out.append(f'  <text x="24" y="{88 + k * 17}" fill="{c["suave"]}" font-family="{SANS}" font-size="12">{t(linha)}</text>')
    x = 24
    for s in stack:
        cw = int(largura(s, 10.5) + 18)
        out.append(f'''  <g transform="translate({x}, {h - 40})">
    <rect width="{cw}" height="22" rx="11" fill="{c['chip']}" stroke="{c['card_borda']}" stroke-width="1"/>
    <text x="{cw / 2}" y="15" text-anchor="middle" fill="{cor}" font-family="{MONO}" font-size="10.5" font-weight="600">{t(s)}</text>
  </g>''')
        x += cw + 6
    out.append("</svg>")
    return "\n".join(out)


def main():
    ASSETS.mkdir(exist_ok=True)
    for tema, c in TEMAS.items():
        (ASSETS / f"topo-{tema}.svg").write_text(hero(c), encoding="utf-8")
        (ASSETS / f"pipelines-{tema}.svg").write_text(pipelines(c), encoding="utf-8")
        for i, (slug, nome, desc, stack) in enumerate(PROJETOS):
            (ASSETS / f"card2-{slug}-{tema}.svg").write_text(card(c, i, nome, desc, stack), encoding="utf-8")
    print("ok:", len(list(ASSETS.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()
