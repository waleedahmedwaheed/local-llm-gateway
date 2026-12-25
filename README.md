# Local LLM Gateway

OpenAI-compatible gateway for local LLMs with routing, fallbacks, and simple usage logs.

Useful when you want private inference, lower cost, or hybrid local + cloud routing.

## Features

- OpenAI-style request/response shape
- Local-first routing with cloud fallback
- Per-request latency and token notes
- Model alias map (ast, quality, embed)

## Project layout

```text
src/
  gateway.py     # route + stub inference
  models.py      # model aliases
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.gateway --prompt "Summarize local LLMs"
```

## Routing idea

```text
Request -> choose model alias -> local runtime -> fallback provider -> log
```

## Roadmap

- [ ] llama.cpp / Ollama backend
- [ ] Streaming responses
- [ ] Auth keys per client
- [ ] Cost comparison dashboard

## License

MIT
