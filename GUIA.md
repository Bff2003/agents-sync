# Guia Básico — `agents`

Este guia explica de forma simples o que é a pasta `.agents` e como usar os comandos principais no dia a dia.

---

## 1. O que é isto?

O `agents` é uma ferramenta que centraliza as configurações dos teus assistentes de IA (como **Claude Code**, **Copilot** e **Antigravity**) num só sítio.

Como correste `agents start -g`, a configuração ficou **global** (para todo o teu utilizador) dentro de:
```text
/home/bfarrobinha/.agents/
```

---

## 2. Comandos principais

> **Nota:** Como configuraste em modo global (`-g`), usa **`-g`** nos comandos (ou corre-os a partir de `/home/bfarrobinha`, nunca dentro de `~/.agents/` sem `-g`).

| Comando | Para que serve |
| :--- | :--- |
| `agents status -g` | Mostra o estado atual das integrações configuradas. |
| `agents doctor -g` | Verifica se há erros ou problemas na configuração. |
| `agents sync -g` | Sincroniza as alterações que fizeres no `agents.json` com as ferramentas. |
| `agents sync -g --check` | Verifica se está tudo sincronizado sem alterar ficheiros. |
| `agents start` | Inicia/configura o `agents` apenas dentro da pasta de um projeto específico (sem `-g`). |

---

## 3. Ficheiros importantes nesta pasta

- **`agents.json`** — O ficheiro principal onde defines que ferramentas queres ativas e as suas opções.
- **`mcp_config.json`** — Lista de servidores/ferramentas extra (MCP) sincronizada para o Antigravity.
- **`skills/`** — Pasta onde ficam guardadas *skills* (instruções reutilizáveis para os agentes).

---

## 4. Dica rápida para o dia a dia

1. **Se quiseres usar num projeto novo:** vai à pasta do projeto e corre `agents start` (sem `-g`) se quiseres regras específicas só para esse projeto.
2. **Se alterares alguma coisa no `agents.json`:** corre `agents sync` logo a seguir para aplicar as mudanças.
3. **Se algo parecer errado:** corre `agents doctor` para ver o diagnóstico.
