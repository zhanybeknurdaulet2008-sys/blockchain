# Blockchain Assignment 1

**Author:** Nurdaulet (Astana IT University)  
**Repository:** `https://github.com/zhanybeknurdaulet2008-sys/blockchain.git`  
**Branch:** `assignment-1`  
**Last verified commit:** `f984d8f786cd346685e2bf41687dd6277db451c6`

## Project Structure

- `sha256_generated.py` — SHA-256 hashing module
- `merkle_generated.py` — Merkle tree construction and proof verification
- `blockchain_generated.py` — Blockchain data structure, mining (PoW), persistence, and chain verification
- `main_generated.py` — Interactive CLI client for miner nodes
- `test_all.py` — Unit tests for hashing, Merkle trees, mining, and verification
- `chain.json` — Persisted blockchain state
- `PROMPTS.md` — Log of prompts and AI-assisted development steps

## How to Run

### 1. Run Unit Tests

```bash
python3 -m unittest discover -v
2. Start CLI Miner Nodes

First miner (Miner1_artificial):

python3 main_generated.py Miner1_artificial chain.json

Second miner (Miner2_artificial) on the same chain.json:

python3 main_generated.py Miner2_artificial chain.json
3. CLI Menu Actions
1 — Add a record
2 — Show waiting records
3 — Mine a new block
4 — Verify chain integrity
5 — Show blocks and block details
6 — Check a record with a Merkle proof
0 — Exit


Verification Summary
Chain state: 3 blocks (#0 genesis, #1 mined with nonce 173, #2 mined with nonce 781)
Valid chain check: Blockchain is valid (neural) on both Miner1_artificial and Miner2_artificial
Tamper detection: Modifying a record in Block #