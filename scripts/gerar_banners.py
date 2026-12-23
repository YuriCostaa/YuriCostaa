"""Gera o banner (escuro e claro) do topo do README de cada repositório.

Uso: python scripts/gerar_banners.py <pasta_saida>
Cria <pasta_saida>/<repo>/assets/banner-dark.svg e banner-light.svg.
"""
import sys
from pathlib import Path

from gerar_svgs import MONO, SANS, TEMAS, fundo, largura, quebrar, t

BANNERS = {
    "memoria_IA": ("MCP  ·  LOCAL-FIRST  ·  OPEN SOURCE", "memoria-ia",
                   "Memória local-first para conversas de IA: busque e continue de onde parou em qualquer PC ou IA (Claude, Gemini, Antigravity, Muse).",
                   ["Node.js 22", "MCP", "SQLite FTS5", "Extensão Chrome", "Markdown"]),
    "traduzai-discord": ("DISCORD  ·  TRADUÇÃO EM TEMPO REAL  ·  OPEN SOURCE", "TraduzAí",
                         "O que está em outro idioma aparece em português, e o que você escreve sai no idioma que escolher.",
                         ["JavaScript", "BetterDiscord", "Userscript", "Node.js"]),
    "YzzyAgentAI": ("CLAUDE CODE  ·  ANTIGRAVITY  ·  MCP", "YzzyAgentAI",
                    "Claude Code (Opus) + Antigravity (agy) num só orquestrador, com roteamento por cota, failover e economia de contexto.",
                    ["TypeScript", "Node.js", "MCP", "Hooks"]),
    "etl-migracao-clientes": ("ETL  ·  MIGRAÇÃO DE DADOS  ·  QUALIDADE", "Migração de Dados: Cadastro de Clientes",
                              "Extração, regras de relevância, transformação, validação contra tabelas de check, carga e reconciliação (dados fictícios).",
                              ["Python", "SQL", "SQLite", "pytest"]),
    "robo-relatorio-vendas": ("RPA  ·  AUTOMAÇÃO WEB", "Robô de Relatório de Vendas",
                              "Entra num portal, baixa a planilha de vendas do mês, calcula os indicadores e envia o resumo com o relatório em anexo.",
                              ["Python", "Playwright", "openpyxl"]),
    "monitoramento-agua-api": ("API REST  ·  JAVA  ·  UCB", "Monitoramento de Consumo de Água",
                               "API REST para registrar e consultar leituras de hidrômetros, com autenticação JWT e um dashboard web simples.",
                               ["Java 17", "Spring Boot", "Spring Security", "JPA", "MySQL"]),
    "binder-pokemon-tcg": ("WEB APP  ·  POKÉMON TCG", "Binder Master Set: Zeraora & Meowth",
                           "Binder digital para acompanhar a coleção de cartas do Pokémon TCG em português, com cada bolso representando uma versão da carta.",
                           ["HTML", "CSS", "JavaScript"]),
    "monitoramentodeagua": ("BANCO DE DADOS  ·  MODELAGEM  ·  UCB", "Monitoramento de Água: Banco de Dados",
                            "Modelagem relacional com endereços, imóveis, contratos, pessoas, hidrômetros, leituras e alertas de consumo.",
                            ["MySQL", "DDL", "DML"]),
    "GRASP": ("JAVA  ·  PADRÕES DE PROJETO", "GRASP",
              "Sistema de pedidos de lanchonete aplicando os padrões GRASP Controller e Creator.",
              ["Java", "POO", "GRASP"]),
}


def banner(c, eyebrow, titulo, desc, stack):
    w, h = 880, 224
    linhas = quebrar(desc, 100)[:2]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{t(titulo)}">']
    out.append(fundo(w, h, c, "b"))
    out.append(f'  <text x="36" y="46" fill="{c["p1"]}" font-family="{MONO}" font-size="11" font-weight="600" letter-spacing="1.4">{t(eyebrow)}</text>')
    out.append(f'  <text x="36" y="88" fill="{c["texto"]}" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="-0.5">{t(titulo)}</text>')
    for k, linha in enumerate(linhas):
        out.append(f'  <text x="36" y="{118 + k * 20}" fill="{c["suave"]}" font-family="{SANS}" font-size="14">{t(linha)}</text>')
    x, y = 36, 118 + len(linhas) * 20 + 14
    for i, s in enumerate(stack):
        cor = c["p1"] if i % 2 == 0 else c["p2"]
        cw = int(largura(s, 12) + 40)
        out.append(f'''  <g transform="translate({x}, {y})">
    <rect width="{cw}" height="30" rx="8" fill="{c['chip']}" stroke="{c['card_borda']}" stroke-width="1"/>
    <circle cx="14" cy="15" r="3.5" fill="{cor}"/>
    <text x="25" y="19.5" fill="{c['texto']}" font-family="{SANS}" font-size="12" font-weight="500">{t(s)}</text>
  </g>''')
        x += cw + 10
    out.append("</svg>")
    return "\n".join(out)


def main(saida):
    for repo, (eb, tit, desc, stack) in BANNERS.items():
        pasta = Path(saida) / repo / "assets"
        pasta.mkdir(parents=True, exist_ok=True)
        for tema, c in TEMAS.items():
            (pasta / f"banner-{tema}.svg").write_text(banner(c, eb, tit, desc, stack), encoding="utf-8")
    print("ok:", len(BANNERS), "banners")


if __name__ == "__main__":
    main(sys.argv[1])
