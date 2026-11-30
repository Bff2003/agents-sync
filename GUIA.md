# Guia Rápido — `~/.agents`

Este guia explica como organizar e sincronizar os teus **MCPs**, **Skills**, **Agents** e **Prompts** entre todas as ferramentas de IA (Antigravity/Gemini, Claude Code, VS Code, Cursor, Windsurf e OpenCode) usando o `sync.py`.

---

## 1. Estrutura da pasta

```text
~/.agents/
├── mcp_config.json    # Servidores MCP
├── skills/            # Skills reutilizáveis
├── agents/            # Perfis de agentes
├── prompts/           # Prompts / comandos reutilizáveis
├── presets/           # Presets específicos por tipo de projeto
│   └── <nome>/        # (mcp_config.json, skills/, agents/, prompts/)
├── sync.py            # Corre todos os syncs
├── sync_mcp.py        # Só MCPs
├── sync_skills.py     # Só Skills
├── sync_agents.py     # Só Agents
└── sync_prompts.py    # Só Prompts
```

---

## 2. Sincronização Global

Para aplicar tudo globalmente no teu utilizador:

```bash
python3 ~/.agents/sync.py
```

---

## 3. Sincronização Local (num projeto)

Abre o terminal na pasta do projeto (ex: terminal integrado do VS Code) e escolhe:

- **Usar a configuração base (`~/.agents/`):**
  ```bash
  python3 ~/.agents/sync.py --local
  ```

- **Usar um preset (`~/.agents/presets/<nome>/`):**
  ```bash
  python3 ~/.agents/sync.py --preset <nome>
  ```

*(Se não estiveres dentro da pasta do projeto, podes passar `--project /caminho/do/projeto`.)*

---

## 4. Sincronizar apenas uma parte

Cada script pode ser corrido sozinho e aceita `--local`, `--preset <nome>` e `--project <dir>`:

```bash
python3 ~/.agents/sync_mcp.py
python3 ~/.agents/sync_skills.py
python3 ~/.agents/sync_agents.py
python3 ~/.agents/sync_prompts.py
```

---

## 5. Dica para Git nos projetos

Se não quiseres enviar os ficheiros sincronizados para o repositório do projeto, adiciona ao `.gitignore`:

```gitignore
.mcp.json
.vscode/mcp.json
.claude/
.gemini/
.cursor/
.windsurf/
.opencode/
opencode.json
```
