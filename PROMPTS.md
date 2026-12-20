# PROMPTS.md

# Development and Implementation Log

This file documents the development process, implementation steps, and testing performed while building and verifying `blockchain_assignment1`.

## 1. Core Implementation & Modules

- Implemented the SHA-256 hashing algorithm in `sha256_generated.py`.
- Developed Merkle Tree and Merkle Proof functionality in `merkle_generated.py`.
- Created blockchain block linking, Proof-of-Work mining, JSON data persistence (`chain.json`), and blockchain validation in `blockchain_generated.py`.
- Developed a command-line interface (`main_generated.py`) with menu options for adding records, mining blocks, viewing block details, validating the blockchain, and verifying Merkle proofs.

## 2. Testing & Multi-Client Verification

- Created and executed unit tests (`test_all.py`) to verify hashing, Merkle roots, and block validation.
- Inspected block details using option `5` and verified blockchain validity using option `4`.
- Tested Merkle Proof verification using option `6` for records stored in `Block #1`.
- Ran `Miner2_artificial` using the shared `chain.json` file to verify that multiple clients could read and validate the same blockchain data.

## 3. Tamper Detection & Git Workflow

- Modified a record inside `Block #1` in `chain.json` to test the blockchain's tamper-detection mechanism.
- Used the verification function to confirm that the modified data caused a Merkle root mismatch.
- Initialized a Git repository and created the `assignment-1` branch.
- Uploaded the project to GitHub:
  https://github.com/zhanybeknurdaulet2008-sys/blockchain.git
- Successfully committed and pushed the project with commit hash:
  `f984d8f786cd346685e2bf41687dd6277db451c6`