# zkOrigoPlus - Developer SDK & Toolkit

This repository contains a public, stateless SDK and developer toolkit for zkOrigoPlus — a compliance validation layer designed to integrate with Hedera and an API Gateway backend.

Important: This repo is developer-facing only. It contains no private keys, no proprietary ML/model artifacts, and no closed-source business logic. All network endpoints in SDK request templates use safe placeholders.

Repository layout:
- /sdk/ — Python SDK wrappers (typed, read-only, formatting-only).
- /samples/ — Python and Node.js examples, and curl examples for common flows.
- /docs/ — Architecture, Hedera integration, stateless model and API usage guides.
- /tests/ — Mock tests for SDK wrappers.
- root: LICENSE, CONTRIBUTING.md, SECURITY.md, .gitignore, package.json (for samples), pyproject.toml (for SDK).

Goals:
- Provide clear, enterprise-grade developer tools and templates.
- Demonstrate integration patterns for Hedera Mirror Node, HCS logging, ISO20022 generation, stateless risk checks, wallet validation, and a dummy ZK verification interface.
- Avoid any production secrets or backend logic.

Getting started (Python SDK):
1. Install dependencies:
   pip install -r requirements.txt
   (Or use the pyproject.toml / poetry recommended workflow.)

2. Run the Python sample:
   python samples/python/example.py

Node.js samples:
1. cd samples/nodejs
2. npm install
3. node index.js

Contact:
This SDK is intended as an example integration for the Hedera ecosystem and for onboarding partners to zkOrigoPlus integrations. For questions, open an issue or reach out to the maintainers.
