# Guia Completo — `~/.agents`

Sistema simples em Python (zero dependências) para gerir e sincronizar **MCPs**, **Skills**, **Agents** e **Prompts** entre **Antigravity/Gemini**, **Claude Code**, **VS Code**, **Cursor**, **Windsurf** e **OpenCode**.

---

## 1. Estrutura da pasta

```text
~/.agents/
├── mcp_config.json    # Servidores MCP (mcpServers)
├── skills/            # Skills reutilizáveis (SKILL.md)
├── agents/            # Perfis de agentes
├── prompts/           # Prompts / comandos reutilizáveis
├── presets/           # Presets específicos por tipo de projeto
│   └── <nome>/        # (mcp_config.json, skills/, agents/, prompts/)
├── sync.py            # Script principal (corre tudo + menu interativo)
├── sync_mcp.py        # Só MCPs
├── sync_skills.py     # Só Skills
├── sync_agents.py     # Só Agents
├── sync_prompts.py    # Só Prompts
└── utils.py           # Funções partilhadas
```

---

## 2. Sincronização Global

Aplica a configuração de `~/.agents/` globalmente no teu utilizador:

```bash
python3 ~/.agents/sync.py
```

O script pergunta de forma interativa para quais ferramentas queres sincronizar:
- Escreve os números separados por vírgula (ex: `1,3,6`)
- Ou carrega em **Enter** para sincronizar todas
- Para saltar a pergunta (ex: num atalho/script), usa `--all`:
  ```bash
  python3 ~/.agents/sync.py --all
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

*(Se não estiveres dentro da pasta do projeto, passa `--project /caminho/do/projeto`.)*

---

## 4. Unsync (remover symlinks)

Remove apenas os symlinks criados pelo `sync.py` (nunca apaga pastas reais):

```bash
# Unsync global
python3 ~/.agents/sync.py --unsync

# Unsync local (num projeto)
python3 ~/.agents/sync.py --local --unsync
```

---

## 5. Scripts individuais

Cada script pode ser corrido sozinho e aceita `--local`, `--preset <nome>` e `--project <dir>`:

```bash
python3 ~/.agents/sync_mcp.py
python3 ~/.agents/sync_skills.py
python3 ~/.agents/sync_agents.py
python3 ~/.agents/sync_prompts.py
```

---

## 6. Dica para Git nos projetos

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
