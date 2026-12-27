<div align="center">

<img src="./assets/vybe-logo.svg" width="84" height="84" alt="VYBE Intelligence Vault" />

# VYBE INTELLIGENCE VAULT
### *Schema-Gated AI Intelligence Index, Live Agent Memory & Canonical Knowledge Graph*

<p align="center">
  <b>A living, self-updating intelligence vault indexing verified AI Agents, RAG Architectures, MCP Tooling, Open-Weight Models, and Frontier Research.</b>
</p>

<p align="center">
  <a href="https://rxmna8502.github.io/vybe-intelligence-vault/"><img src="https://img.shields.io/badge/WEB%20INDEX-EDITORIAL%20UI-E05A47?style=for-the-badge" alt="Web Index" /></a>
  <a href="#schema-gate--anti-slop-truth-engine"><img src="https://img.shields.io/badge/SCHEMA-JSON%202020--12-5BA88F?style=for-the-badge" alt="JSON Schema 2020-12" /></a>
  <a href="#zero-install-mcp-integration"><img src="https://img.shields.io/badge/MCP%20SERVER-ZERO%20INSTALL-E5A93C?style=for-the-badge" alt="MCP Server" /></a>
  <a href="#canonical-nodes--deduplication"><img src="https://img.shields.io/badge/CANONICAL%20NODES-50%2C924-141413?style=for-the-badge" alt="Canonical Nodes" /></a>
  <a href="https://github.com/rxmna8502/vybe-intelligence-vault/actions"><img src="https://img.shields.io/badge/RELEASE%20CADENCE-EVERY%204H-5BA88F?style=for-the-badge&logo=githubactions&logoColor=white" alt="4h Release Cadence" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/LICENSE-MIT-F0ECE1?style=for-the-badge" alt="License" /></a>
</p>

[![Listed on ValtersIT IT Projects](https://www.valtersit.com/it-projects/badge.svg)](https://www.valtersit.com/it-projects/)

<p align="center">
  <a href="#what-changed-in-v3"><b>v3 Architecture</b></a> |
  <a href="#instant-ide-superpower-npx-vybe-vault-sync"><b>1-Second Sync</b></a> |
  <a href="#schema-gate--anti-slop-truth-engine"><b>Schema Gate</b></a> |
  <a href="#zero-install-mcp-integration"><b>MCP Server</b></a> |
  <a href="#unified-cli-tooling"><b>CLI Tools</b></a> |
  <a href="#cognitive-taxonomy"><b>Taxonomy</b></a> |
  <a href="#production-blueprints--sprints"><b>Blueprints</b></a>
</p>

---

### Instant IDE Superpower: `npx vybe-vault sync`
**Give Cursor, Claude Desktop, Windsurf, or VS Code instant, zero-hallucination memory of verified AI architectures:**

```bash
# Run inside any repository:
npx vybe-vault sync
```

*Detects your local stack (Node/TypeScript, Python, Next.js, LangGraph, vLLM, FastMCP, etc.), fetches only the lightweight `rules-index.json` (~161 KB), and injects verified constraints directly into `.cursorrules`, `AGENT.md`, and `.windsurfrules`. The full `vybe-nodes.db` SQLite FTS5 index is downloaded lazily and SHA-256 verified only when you run `search` or `mcp`.*

</div>

---

## What Changed in v3

> **Static "Awesome Lists" and git-as-database indexes do not scale.** Committing 12 MB+ generated index files on every harvest cycle bloats git history and causes merge conflicts.

In **v3**, Vybe formally splits **data** from **execution**:

1. **`vybe-intelligence-vault` (This Repository — Pure Data & Blueprints):** Holds canonical, human-readable Markdown nodes (`ai/`), engineering sprints (`learning-paths/`), system maps (`maps/`), and domain skills (`skills/`). Monster `_index/*.md` commits are replaced by versioned release artifacts.
2. **`vybe-engine` (Ingestion, Validation & Serving Core):** Houses the JSON Schema 2020-12 gate (`vybe-gate`), 2-pass incremental harvester (`vybe-harvester`), unified SQLite FTS5 query core (`@vybe/core`), and thin CLI, MCP, and Web adapters.

### Core Architecture

```
                     ┌──────────────────────────────────────┐
                     │    2-PASS INCREMENTAL HARVESTER      │
                     │    (vybe-harvester • every 4 hours)  │
                     │  Pass 1: Fetch -> Hash -> Deduplicate│
                     │  Pass 2: Content-hash cached evals   │
                     └──────────────────┬───────────────────┘
                                        │
                                        ▼
                     ┌──────────────────────────────────────┐
                     │    SCHEMA GATE & ANTI-SLOP FILTER    │
                     │       (vybe-gate • Python/Pydantic)  │
                     │  • JSON Schema 2020-12 validation    │
                     │  • Strict types (no None/N/A/future) │
                     │  • ftfy UTF-8 & mojibake repair      │
                     └──────────────────┬───────────────────┘
                                        │
                                        ▼
                     ┌──────────────────────────────────────┐
                     │       UNIFIED PIPELINE BUILDER       │
                     │   vybe-nodes.db (SQLite FTS5 bm25)   │
                     │   rules-index.json • manifest.json   │
                     │   SHA-256 verified GitHub Releases   │
                     └──────────────────┬───────────────────┘
                                        │
              ┌─────────────────────────┼─────────────────────────┐
              ▼                         ▼                         ▼
   ┌────────────────────┐    ┌────────────────────┐    ┌────────────────────┐
   │   THIN NODE CLI    │    │  ZERO-INSTALL MCP  │    │  EDITORIAL WEB UI  │
   │  npx vybe-vault    │    │   Node + FastMCP   │    │  index / nodes /   │
   │  sync | search     │    │  Shared @vybe/core │    │  privacy / terms   │
   └────────────────────┘    └────────────────────┘    └────────────────────┘
```

---

## Canonical Nodes & Deduplication

Raw vault harvesting previously generated **160,000+ overlapping markdown files** across mirrors, duplicates, and unvalidated scrapes. The v3 ingestion pipeline enforces strict canonical entity resolution and SHA-256 content-hash deduplication:

- **51,061** raw topic markdown files audited from `ai/`
- **50,924** schema-valid canonical nodes indexed in `vybe-nodes.db` (SQLite FTS5 with `bm25()` ranking)
- **300** highest-signal stack rules packaged into `rules-index.json` for sub-second `npx vybe-vault sync`

---

## Schema Gate & Anti-Slop Truth Engine

Every node entering the index must pass **`vybe-gate`** (`node.schema.json`, JSON Schema 2020-12 + Pydantic v2) and CI schema validation (`vault-schema-validation.yml`):

| Gate | Enforcement | Status |
|---|---|:---:|
| **1. Strict Frontmatter Types** | Rejects stringified `"None"`, `"N/A"`, empty authors, and future-dated timestamps | Enforced |
| **2. Canonical Identity** | Required `resource_id`, `source_url`, `content_hash`, `extractor_version`, `schema_version` | Enforced |
| **3. Encoding & Mojibake Repair** | `ftfy` + UTF-8 normalization replacing lossy `latin-1` fallbacks | Enforced |
| **4. Deduplication & Lifecycle** | Content-hash incremental harvesting + `active` / `degraded` / `archived` states | Enforced |
| **5. Reproducibility Checks** | Dependency verification, grounded AST signals, and signed SHA-256 release manifests | Enforced |

---

## Editorial Web Explorer

The v3 web interface replaces heavy WebGL bundles with a fast, gradient-free dark editorial UI (`#141413` warm charcoal, `#F0ECE1` cream, `#E05A47` coral, `#E5A93C` ochre, `#5BA88F` mineral teal) bridged directly to the latest `manifest.json` and `rules-index.json` release artifacts:

- **Overview (`index.html`)**: Live canonical node metrics, architecture summary, featured verified nodes with source modal inspection, and smooth fade-out transition to the full directory.
- **Full Node Directory (`nodes.html`)**: Instant client-side search, category pill filtering (`Agents`, `RAG`, `Models`, `Research`), and clickable source links for every indexed entry.
- **Policy & Governance (`privacy.html`, `terms.html`)**: Dedicated privacy policy, terms & conditions, and release ledger links.

---

## Zero-Install MCP Integration

Connect Claude Desktop, Cursor, or Windsurf directly to `@vybe/core` with **zero cloning and zero Python virtual environments**:

### 1. Claude Desktop (`claude_desktop_config.json`)
```json
{
  "mcpServers": {
    "vybe-vault": {
      "command": "npx",
      "args": ["-y", "vybe-vault", "mcp"]
    }
  }
}
```

### 2. Cursor IDE (`.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "vybe-vault": {
      "command": "npx",
      "args": ["-y", "vybe-vault", "mcp"]
    }
  }
}
```

### 3. Python FastMCP Adapter (Alternative)
A thin Python FastMCP server (`adapters/mcp-python/` in `vybe-engine`) shares the exact same `vybe-nodes.db` SQLite FTS5 query semantics as the Node CLI and MCP bridge.

---

## Unified CLI Tooling

All CLI commands wrap `@vybe/core` (`node:sqlite` + FTS5, Node ≥ 22, zero runtime dependencies):

```bash
# Inject verified stack rules into .cursorrules, AGENT.md, and .windsurfrules (downloads rules-index.json only)
npx vybe-vault sync

# Full-text BM25 search across 50,924 canonical nodes in vybe-nodes.db
npx vybe-vault search "graphrag"

# Launch stdio MCP server for IDE and agent clients
npx vybe-vault mcp

# Inspect local cache paths, Node version, and SQLite FTS5 index stats
npx vybe-vault info

# Print CLI version
npx vybe-vault --version
```

---

## Cognitive Taxonomy

<table>
  <tr>
    <th width="25%">Sector</th>
    <th width="50%">Focus Areas</th>
    <th width="25%">Primary Directory</th>
  </tr>
  <tr>
    <td><b>AI Agents</b></td>
    <td>Autonomous loops, tool calling, memory persistence, multi-agent swarms, ReAct architectures.</td>
    <td><code>ai/agents/</code></td>
  </tr>
  <tr>
    <td><b>RAG Systems</b></td>
    <td>GraphRAG, hybrid retrieval, vector indices, semantic caching, rerankers, contextual embeddings.</td>
    <td><code>ai/rag/</code></td>
  </tr>
  <tr>
    <td><b>Releases & Models</b></td>
    <td>Open-weight releases, vLLM, TensorRT-LLM, Ollama, quantization (GGUF, EXL2), structured outputs.</td>
    <td><code>ai/releases/</code></td>
  </tr>
  <tr>
    <td><b>Resources & Tools</b></td>
    <td>Developer tooling, SDKs, MCP integrations, evaluation suites, and production utilities.</td>
    <td><code>ai/resources/</code></td>
  </tr>
  <tr>
    <td><b>Breakthroughs</b></td>
    <td>High-impact preprints, frontier model papers, evaluation benchmarks, architectural disclosures.</td>
    <td><code>ai/research/</code></td>
  </tr>
</table>

---

## Production Blueprints & Sprints

Accelerate your engineering lifecycle with curated execution plans and system architectures preserved in this vault:

### Featured: The $0 Local AI Engineering Stack
Build a frontier AI development rig with zero subscriptions, zero paid API keys, and 100% offline privacy:
- Read the complete blueprint: [The Zero-Dollar ($0) Local AI Engineering Stack](learning-paths/zero-dollar-local-ai-stack.md)

### 8 Accelerated 7-Day Sprints
| Track | Focus | Blueprint |
|---|---|---|
| **Agent Engineering** | Multi-agent coordination, tool execution & self-correction | [7-Day Agent Builder](learning-paths/7-day-agent-builder.md) |
| **Foundation Engineering** | Fine-tuning, quantization, evaluations & synthetic data | [7-Day AI Engineering](learning-paths/7-day-ai-engineering.md) |
| **Generative Frontend** | Real-time streaming UI & interactive agent interfaces | [7-Day AI Frontend](learning-paths/7-day-ai-frontend.md) |
| **Enterprise SaaS** | Multi-tenant RAG, billing integration & tenant security | [7-Day AI SaaS Builder](learning-paths/7-day-ai-saas-builder.md) |
| **Pipeline Automation** | Fault-tolerant workers, scheduled triggers & resilience | [7-Day Automation Builder](learning-paths/7-day-automation-builder.md) |
| **Production LLMOps** | Tracing, telemetry, semantic caching & cost controls | [7-Day LLMOps](learning-paths/7-day-llmops.md) |
| **MCP Tool Authoring** | Protocol server development, stdio clients & tools | [7-Day MCP Builder](learning-paths/7-day-mcp-builder.md) |
| **Advanced RAG** | Hierarchical chunking, hybrid vector search & reranking | [7-Day RAG Builder](learning-paths/7-day-rag-builder.md) |

### 6 Production Stacks
- [Essential 3D WebDev Blueprint](workspace-archive/best-of/essential-3d-webdev.md)
- [Essential Agent Building Blueprint](workspace-archive/best-of/essential-agent-building.md)
- [Essential AI Engineering Blueprint](workspace-archive/best-of/essential-ai-engineering.md)
- [Essential Automation Blueprint](workspace-archive/best-of/essential-automation.md)
- [Essential Frontend AI UI Blueprint](workspace-archive/best-of/essential-frontend-ai-ui.md)
- [Essential RAG Stack Blueprint](workspace-archive/best-of/essential-rag-stack.md)

---

## Repository Map

```
vybe-intelligence-vault/        # Canonical Markdown Knowledge & Blueprints
├── assets/
│   └── vybe-logo.svg           # Official Concept 03 multi-color mark
├── ai/                         # Canonical domain knowledge nodes
│   ├── agents/                 # Multi-agent architectures & frameworks
│   ├── rag/                    # Retrieval & vector systems
│   ├── releases/               # Model & framework releases
│   ├── research/               # Papers & preprints
│   └── resources/              # Developer tooling & SDKs
├── learning-paths/             # 7-day engineering sprint blueprints
├── maps/                       # System architecture maps
├── skills/                     # Domain capability checklists
└── truth-engine/               # Reproducibility & verification specifications

vybe-engine/                    # Decoupled Engine, Indexer & Thin Adapters
├── core/                       # @vybe/core (node:sqlite + FTS5 bm25 query core)
├── validate/                   # vybe-gate (JSON Schema 2020-12 + Pydantic v2)
├── harvester/                  # vybe-harvester (2-pass content-hash pipeline)
├── pipeline/                   # Build vybe-nodes.db + rules-index.json + manifest.json
├── adapters/
│   ├── cli/                    # vybe-vault v3 thin CLI
│   ├── mcp-node/               # Zero-install stdio MCP server
│   ├── mcp-python/             # Python FastMCP server
│   └── web/                    # Editorial Web UI (index, nodes, privacy, terms)
└── .github/workflows/          # ci.yml, publish-artifacts.yml (4h), vault-schema-validation.yml
```

---

## Submitting Intelligence & Audits

Have you built or discovered a breakthrough AI library, paper, tool, or MCP server?

- **Submit a Candidate**: Open an issue using our [Submit Resource Template](https://github.com/rxmna8502/vybe-intelligence-vault/issues/new?template=submit-resource.yml).
- **Contribute Your Own Skills**: Open a PR adding your skill files under `skills/<your-github-username>/` (for example, `skills/<your-github-username>/my-skill/SKILL.md`). Our `Skills Ownership Guard` workflow enforces that contributors can only add or edit files in their own folder and cannot modify or delete anyone else's skills.
- **Schema Validation**: All submissions are automatically checked against `node.schema.json` before entering the 4-hour release build.

---

<div align="center">

**[Vybe Intelligence Vault](https://github.com/rxmna8502/vybe-intelligence-vault)** — Engineered by <a href="https://github.com/rxmna8502">@rxmna8502</a>

*Schema-Gated Intelligence Infrastructure for the Agentic Era.*

</div>
