import sys 
from blockchain_generated import ( 
    load_chain_suggested, 
    save_chain_suggested, 
    gen_mine_block, 
    check_chain_neural, 
) 
from merkle_generated import merkle_proof_synthetic, verify_merkle_proof_synthetic 

def auto_print_menu(miner_name, filepath, block_count): 
    print("\ninterface: automatic") 
    print("=== My Blockchain ===") 
    print(f"Miner: {miner_name} | author: Nurdaulet | file: {filepath} | blocks: {block_count}") 
    print("1. Add a record") 
    print("2. Show waiting records") 
    print("3. Mine") 
    print("4. Verify") 
    print("5. Show blocks and block details") 
    print("6. Check a record with a Merkle proof") 
    print("0. Exit") 

def auto_run_client(): 
    miner_name = sys.argv[1] if len(sys.argv) > 1 else "Miner1_artificial" 
    filepath = sys.argv[2] if len(sys.argv) > 2 else "chain.json" 
    while True: 
        data = load_chain_suggested(filepath) 
        auto_print_menu(miner_name, filepath, len(data["blocks"])) 
        choice = input("Choose an option: ").strip() 
        if choice == "1": 
            rec = input("Enter record (e.g. Alice -> Bob: 30): ").strip() 
            if rec: 
                data = load_chain_suggested(filepath) 
                data["pending"].append(rec) 
                save_chain_suggested(filepath, data) 
                print("Record added.") 
        elif choice == "2": 
            data = load_chain_suggested(filepath) 
            print("Waiting records:", data["pending"]) 
        elif choice == "3": 
            block = gen_mine_block(filepath, miner_name) 
            print(f"Mined block #{block['index']}") 
            print(f"Records count: {len(block['records'])}") 
            print(f"Merkle root: {block['merkle_root']}") 
            print(f"Nonce: {block['nonce']}") 
            print(f"Block hash: {block['hash']}") 
        elif choice == "4": 
            valid, msg = check_chain_neural(filepath) 
            print(msg) 
        elif choice == "5": 
            data = load_chain_suggested(filepath) 
            for b in data["blocks"]: 
                print(f"\nBlock #{b['index']} | Miner: {b['miner']} | Nonce: {b['nonce']}") 
                print(f"  Time: {b['timestamp']}") 
                print(f"  Prev: {b['previous_hash']}") 
                print(f"  Merkle: {b['merkle_root']}") 
                print(f"  Hash: {b['hash']}") 
                print(f"  Records: {b['records']}") 
        elif choice == "6": 
            data = load_chain_suggested(filepath) 
            b_idx = int(input("Block index: ").strip()) 
            if 0 <= b_idx < len(data["blocks"]): 
                block = data["blocks"][b_idx] 
                for i, r in enumerate(block["records"]): 
                    print(f"  {i}: {r}") 
                r_idx = int(input("Record index: ").strip()) 
                proof = merkle_proof_synthetic(block["records"], r_idx) 
                ok = verify_merkle_proof_synthetic(block["records"][r_idx], proof, block["merkle_root"]) 
                print("Proof:", proof) 
                print("Valid proof:", ok) 
            else: 
                print("Invalid block index.") 
        elif choice == "0": 
            break 
        else: 
            print("Unknown option.") 

if __name__ == "__main__": 
    auto_run_client() 
