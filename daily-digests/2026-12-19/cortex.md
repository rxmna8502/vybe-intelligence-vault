---
title: "Obelyth/cortex"
content_type: "repo"
engine: "v2"
category: "Orchestrator"
tech_stack: ["TypeScript", "Node.js", "MCP (Model Context Protocol)", "GitHub API", "Vercel (for deployment)", "Markdown", "Git"]
quality_score: 9
rag_relevance: 10
deployment_complexity: "Medium"
tags: ["MCP", "private knowledge base", "citation verification", "markdown notes", "AI assistant integration"]
source: "https://github.com/Obelyth/cortex"
stars: 1
language: "TypeScript"
last_updated: "2026-08-05T02:09:05Z"
discovered_at: "2026-08-05T02:18:05Z"
evaluated_by: "mistral-small-latest"
---

## Summary
Cortex is a private markdown-based memory system served over MCP, enabling trusted AI assistants like Claude to access and cite your notes with verifiable accuracy. It acts as a bridge between your private GitHub repo (containing markdown notes) and MCP clients, ensuring every answer is backed by direct citations from your files.

## Key Features
- Private markdown brain stored in a GitHub repo with git history as the undo mechanism
- Deterministic citation verification for every answer (no model-in-the-loop trust assumptions)
- Nine MCP tools for reading, writing, and reviewing notes with granular access control
- Model-agnostic architecture with allowlisted readers (Claude, OpenAI, Gemini) and default Claude due to proven accuracy
- Guest mode for untrusted assistants with scoped read/propose capabilities and daily budgets

## Why It Matters for RAG Builders
Cortex provides a secure, verifiable way to integrate private knowledge bases with AI assistants, ensuring answers are grounded in direct citations from your files without relying on model-generated summaries.

## Tech Stack Deep Dive
### TypeScript
Automated review identified **TypeScript** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### Node.js
Automated review identified **Node.js** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### MCP (Model Context Protocol)
Automated review identified **MCP (Model Context Protocol)** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### GitHub API
Automated review identified **GitHub API** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### Vercel (for deployment)
Automated review identified **Vercel (for deployment)** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### Markdown
Automated review identified **Markdown** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.

### Git
Automated review identified **Git** as a key module contributing to infrastructure orchestration or cognitive reasoning boundaries in this project.



## Installation
```bash
# Please check the repository README for specific installation instructions.
```

## Related Vault Entries
<!-- Auto-populated by build-index.js based on tech_stack overlap -->
