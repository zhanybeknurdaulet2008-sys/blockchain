# Blockchain Technologies 1: Assignment 1

> **Warning:** This code is a simplified learning project only and has not been audited. Never use it for real data or real money.

## Files containing machine-generated lines (Gemini)
- `sha256_generated.py`
- `merkle_generated.py`
- `blockchain_generated.py`
- `main_generated.py`
- `test_all.py`

## Hash Algorithm
Custom from-scratch implementation of **SHA-256** (`sha256_generated.py`) without any external or built-in cryptographic libraries.

## How to run

Run unit tests:
```bash
python3 -m unittest test_all.py
```

Run two console clients sharing the same file (`chain.json`):
```bash
# Terminal 1
python3 main_generated.py Miner1_artificial chain.json

# Terminal 2
python3 main_generated.py Miner2_artificial chain.json
```
