## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
- O mapa cobre só o código (scripts, skills com código, app). Regras da operação do Instagram, roteiros e legendas são Markdown: leia direto `.claude/skills/obolari-instagram/SKILL.md`.
- Container novo sem graphify: `uv tool install graphifyy==0.9.94` (versão auditada). Sem ele instalado o hook é ignorado sem erro.

## transcrição / legendas

- `scripts/tx.py` faz a transcrição palavra a palavra usada pelas skills `video-falando`, `video-effects` e `obolari-instagram`. Ex.: `python3 scripts/tx.py videos/reel.mp4 --snap --srt legenda.srt`.
- Container novo: `pip install -q faster-whisper` (o `tx.py` precisa) e, se quiser o CLI do whisper da OpenAI para conferência, `pip install -q openai-whisper`. `ffmpeg` e `yt-dlp` já vêm instalados.
- Medido neste container (CPU, int8, 66 s de fala contínua, inclui ~3 s de carga do modelo): `small` 43 s / confiança média 0,963; `large-v3-turbo` 39 s / confiança média 0,995, com a mesma contagem de palavras. **Em CPU o turbo é mais rápido E mais preciso — prefira `--model large-v3-turbo`** para legenda final; `small` (padrão) serve para rascunho rápido.
- Conta ~0,6x o tempo real: um Reel de 60 s leva ~40 s para transcrever.
