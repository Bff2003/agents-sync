# Presets

Cada subpasta em `presets/` representa um preset específico para projetos (ex: `presets/backend/`):

```text
presets/
  <nome-do-preset>/
    mcp_config.json   (opcional)
    skills/           (opcional)
    agents/           (opcional)
    prompts/          (opcional)
```

Para aplicar um preset localmente na pasta de um projeto:

```bash
cd /caminho/do/projeto
python3 ~/.agents/sync.py --preset <nome-do-preset>
```
