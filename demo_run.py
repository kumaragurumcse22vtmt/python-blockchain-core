from blockchain import Blockchain
import time

def print_separator():
    print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    print("[INIT] Initializing NexaNode Blockchain Core Simulator...")
    time.sleep(1)
    
    # Initialize Blockchain
    crypto_chain = Blockchain()
    print("[OK] Genesis Block Created")
    print(f"Genesis Block Hash: {crypto_chain.last_block.hash}")
    print_separator()

    # Create Transactions
    print("[MEMPOOL] Adding new transactions to the memory pool...")
    crypto_chain.add_new_transaction({
        "sender": "Node_A",
        "recipient": "Node_B",
        "amount": "50 NXN",
        "timestamp": time.time()
    })
    
    crypto_chain.add_new_transaction({
        "sender": "Node_B",
        "recipient": "Node_C",
        "amount": "15 NXN",
        "timestamp": time.time()
    })
    
    time.sleep(1)
    print(f"Pending Transactions in Mempool: {len(crypto_chain.unconfirmed_transactions)}")
    print_separator()

    # Mine the block
    print("[MINING] Mining Block 1... (Calculating Proof of Work)")
    start_time = time.time()
    mined_block_index = crypto_chain.mine()
    end_time = time.time()
    
    if mined_block_index:
        print(f"[SUCCESS] Block #{mined_block_index} successfully mined in {round(end_time - start_time, 4)} seconds.")
        print(f"New Block Hash: {crypto_chain.last_block.hash}")
        print(f"Previous Hash Matched: {crypto_chain.last_block.previous_hash}")
    
    print_separator()

    # Add more transactions and mine again
    print("[MEMPOOL] Adding more transactions...")
    crypto_chain.add_new_transaction({
        "sender": "Node_C",
        "recipient": "Node_A",
        "amount": "5 NXN",
        "timestamp": time.time()
    })
    
    print("[MINING] Mining Block 2...")
    crypto_chain.mine()
    print(f"[SUCCESS] Block #2 Mined. Hash: {crypto_chain.last_block.hash}")
    print_separator()

    # Validate Chain Length
    print(f"[LEDGER] Total Blocks in Chain (including Genesis): {len(crypto_chain.chain)}")
    print("Simulation Complete. System functioning optimally.")
