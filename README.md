# ResearchMind AI

Enterprise Multi-Agent Research & Intelligence Platform

ResearchMind AI orchestrates a team of specialized AI agents — planning,
web search, retrieval-augmented generation, fact verification, summarization,
and report writing — to research any topic and produce cited, structured
reports in real time.

## Status
🚧 Under active development. See `docs/` for architecture and roadmap.

## Core Capabilities (planned)
- Multi-agent orchestration via LangGraph
- Web search (DuckDuckGo / Tavily)
- RAG over uploaded PDFs, DOCX, TXT
- Semantic + hybrid retrieval (ChromaDB + sentence-transformers)
- Executive summaries, detailed reports, FAQs, action items
- Markdown / PDF / DOCX export
- Streaming responses
- Swappable LLM backend (Gemini free tier by default, OpenAI-compatible)

## Tech Stack
FastAPI · LangGraph · LangChain · Google Gemini · ChromaDB · PostgreSQL ·
SQLAlchemy · Alembic · Docker

## Getting Started
Setup instructions will be added as the project matures (see `docs/`).

## License
MIT — see `LICENSE`.