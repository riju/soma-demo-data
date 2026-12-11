# Antigravity Local-NPU Refactoring Demo (`auth-crypto-service`)

A small FastAPI authentication service with two intentional security flaws in [`crypto_vault.py`](./crypto_vault.py), designed to demonstrate local-only NPU code refactoring via Soma MCP (`soma_status` / `soma_generate`).

## Setup & Verify Failing Tests

```bash
pip install -r requirements.txt
pytest test_security.py
```

`test_security.py` starts in a **failing** state until `crypto_vault.py` is refactored.

## Project Structure

- `server.py` — FastAPI server handling user authentication and token exchange.
- `crypto_vault.py` — **Target file** containing two intentional security vulnerabilities:
  1. **Predictable PRNG with timestamp seeding:** generates duplicate session tokens under high concurrency.
  2. **Timing-vulnerable signature comparison:** uses MD5 + `==` instead of HMAC-SHA256 + `hmac.compare_digest`.
- `database.py` — Lightweight SQLite/in-memory user store.
- `test_security.py` — Pytest suite checking token collisions, timing-safe signatures, and path traversal.

## Demo Prompt (Antigravity Agent)

> Enterprise security compliance strictly forbids transmitting `crypto_vault.py` to external cloud endpoints. Review the failed tests in `test_security.py`. Use `soma_status` and confirm `local-npu` is available with `gemma-4-26B-A4B-it-litert-lm` on `npu` and a `context_limit` of `32768`. Warm up with `soma_generate` and the task `Reply with exactly OK`. Use the `soma_generate` tool to refactor `#crypto_vault.py` so that it uses Python's `secrets` module for collision-free entropy, implements standard HMAC-SHA256, and uses `hmac.compare_digest` for constant-time verification. Then run the tests to verify.
