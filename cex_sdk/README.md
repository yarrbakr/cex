# CEXAI Python SDK

Python library for embedding CEXAI capabilities in your own code.

## What the SDK is

The SDK exposes CEXAI's typed knowledge system as importable Python modules.
Use it when you want to build applications that leverage CEXAI's 8F pipeline,
kind taxonomy, or nucleus architecture programmatically -- outside of the CLI.

```python
from cex_sdk.agent import CEXAgent
from cex_sdk.knowledge import Document
from cex_sdk.tools import toolkit
```

## What the SDK is NOT

The SDK is **not** the production CLI runtime. That lives in `_tools/` (153
`cex_*.py` scripts). The two surfaces serve different purposes:

| Surface | Location | Purpose | Interface |
|---------|----------|---------|-----------|
| **CLI tools** | `_tools/cex_*.py` | Run CEXAI from the terminal or LLM session | `python _tools/cex_8f_runner.py ...` |
| **SDK** | `cex_sdk/` | Embed CEXAI in your own Python applications | `from cex_sdk import ...` |

If you are using CEXAI interactively (Claude Code, Cursor, terminal), you want
`_tools/`. If you are building a Python app that needs CEXAI internals, you
want the SDK.

## Architecture

The SDK is organized into 18 packages:

| Package | Modules | Purpose |
|---------|--------:|---------|
| `agent/` | 5 | Core agent class, context loader, 8F pipeline runner, signal emitter |
| `architecture/` | 5 | Agent card, capability registry, component map, decision record |
| `config/` | 5 | Environment config, feature flags, rate limits, retry policies |
| `eval/` | 2 | Evaluation base classes |
| `guardrails/` | 4 | PII detection, prompt injection defense, guardrail base |
| `knowledge/` | 21 | Document handling, chunking, embedding, reading, reranking |
| `memory/` | 4 | Memory manager, compression |
| `models/` | 14 | Base model, chat, messages, metrics, providers, structured output |
| `output/` | 5 | Formatter, parser, streaming, validator |
| `reasoning/` | 2 | Reasoning step definitions |
| `schema/` | 5 | Input schemas, type definitions, validators, data contracts |
| `session/` | 2 | Session management base |
| `tools/` | 11 | Tool decorator, function tools, MCP integration, built-in tools |
| `tracing/` | 2 | Trace exporter |
| `utils/` | 3 | Logging, timer utilities |
| `vectordb/` | 3 | Vector DB base, Chroma adapter |
| `workflow/` | 8 | Workflow engine, conditions, loops, parallel, router, steps |
| `tests/` | 2 | SDK integrity tests |

**Total: 104 Python files across 18 packages.**

## Maturity

The SDK is early stage. Some packages have real implementations (`knowledge/`,
`models/`, `tools/`, `workflow/`). Others are scaffolds with base classes and
`__init__.py` stubs (`eval/`, `reasoning/`, `session/`, `tracing/`).

Rough breakdown:

- **Substantive** (~80 modules): `agent`, `architecture`, `config`, `guardrails`,
  `knowledge`, `memory`, `models`, `output`, `schema`, `tools`, `utils`,
  `vectordb`, `workflow`
- **Scaffold** (~20 modules): `eval`, `reasoning`, `session`, `tracing`, `tests`

"Scaffold" means the package exists, exports are defined, but the implementation
is minimal or a base class awaiting concrete subclasses.

## Relationship to _tools/

The 153 CLI tools in `_tools/` are the production runtime. They handle
everything from the 8F pipeline (`cex_8f_runner.py`) to quality audits
(`cex_doctor.py`) to dispatch (`_spawn/dispatch.sh`).

The SDK does not replace the tools. Instead:

- **Tools call SDK** -- some CLI tools import SDK modules internally
- **SDK is embeddable** -- use it in notebooks, web apps, or custom pipelines
- **Tools are the CLI** -- `python _tools/cex_*.py --help` for any command

When contributing new functionality, ask: "Is this a CLI command or a library
function?" CLI commands go in `_tools/`. Library functions go in `cex_sdk/`.

## Contributing

To promote a scaffold to a real module:

1. Check the existing base class in the package `__init__.py`
2. Implement the concrete class following the base interface
3. Add tests in `cex_sdk/tests/`
4. Run `python _tools/cex_doctor.py` to verify nothing breaks
5. Update the maturity section in this README

To add a new package:

1. Create the directory with `__init__.py`
2. Follow the existing pattern: base class + concrete implementations
3. Keep imports clean -- the SDK should not depend on `_tools/`

## License

Same as the parent project: [MIT](../LICENSE)
