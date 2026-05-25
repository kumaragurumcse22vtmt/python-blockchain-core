# Python Blockchain Core

A minimal, foundational implementation of a blockchain backend written entirely in pure Python.

This project was built to demonstrate a deep understanding of the cryptographic concepts that power decentralized systems (like the Decentralized Social Media Platform UI). 

## 🧠 Core Concepts Demonstrated
- **Data Structures**: Implementing a chronologically linked list of `Block` objects.
- **Cryptography**: Using `hashlib` to generate SHA-256 hashes to secure block integrity and immutability.
- **Consensus / Mining**: A fully functional Proof-of-Work (PoW) algorithm to calculate nonces and meet difficulty thresholds.
- **Mempools**: Handling unconfirmed transactions before they are written to the ledger.

## 🚀 How to Run
This project uses pure Python 3. No external libraries or `pip` installs are required.

```bash
# Run the simulation
python demo_run.py
```

## 🏗️ Architecture
- `blockchain.py`: Contains the `Block` and `Blockchain` class logic.
- `demo_run.py`: A simulation script that initiates a genesis block, adds mock transactions, and mines new blocks to the chain.
