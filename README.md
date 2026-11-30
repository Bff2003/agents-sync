# .agents

Configuração centralizada de **MCPs**, **Skills** e **Agents** com sincronização por scripts Python simples (`sync.py`).

## Estrutura

- `mcp_config.json` — Servidores MCP (`mcpServers`)
- `skills/` — Skills reutilizáveis
- `agents/` — Perfis/prompts de agentes
- `prompts/` — Prompts/comandos reutilizáveis
- `presets/<nome>/` — Presets específicos por tipo de projeto (`mcp_config.json`, `skills/`, `agents/`, `prompts/`)
- `sync.py` — Sincroniza tudo (`sync_mcp.py`, `sync_skills.py`, `sync_agents.py`, `sync_prompts.py`)

## Como usar

### 1. Sincronização Global
Aplica a configuração de `~/.agents/` globalmente para **Antigravity/Gemini**, **Claude Code**, **VS Code**, **Cursor**, **Windsurf** e **OpenCode**:

```bash
python3 ~/.agents/sync.py
```

### 2. Sincronização Local (num projeto)
Abre o terminal na pasta do projeto (ex: terminal integrado do VS Code) e corre:

```bash
# Usa a configuração base de ~/.agents/
python3 ~/.agents/sync.py --local

# Ou usa um preset específico de ~/.agents/presets/<nome>/
python3 ~/.agents/sync.py --preset <nome>
```

Isto cria na raiz do projeto:
- `.vscode/mcp.json`, `.mcp.json`, `.cursor/mcp.json`, `opencode.json`
- `.gemini/skills`, `.claude/skills`, `.cursor/skills`, `.windsurf/skills`, `.opencode/skills`
- `.claude/agents`, `.opencode/agents`

*(Podes também passar `--project /caminho/do/projeto` em vez de fazer `cd`.)*

### 3. Scripts individuais
Cada parte pode ser sincronizada em separado (suporta `--local`, `--preset <nome>` e `--project <dir>`):

```bash
python3 ~/.agents/sync_mcp.py
python3 ~/.agents/sync_skills.py
python3 ~/.agents/sync_agents.py
python3 ~/.agents/sync_prompts.py
```

## Dica para `.gitignore` (projetos locais)
Se não quiseres versionar os ficheiros gerados no Git do projeto:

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
