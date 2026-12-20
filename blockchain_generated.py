import json 
import os 
from datetime import datetime 
from sha256_generated import sha256_borrowed 
from merkle_generated import merkle_root_synthetic 

def header_string_suggested(block): 
    return ( 
        f"{block['index']}|{block['timestamp']}|{block['previous_hash']}|" 
        f"{block['merkle_root']}|{block['miner']}|{block['nonce']}" 
    ) 

def calculate_block_hash_suggested(block): 
    return sha256_borrowed(header_string_suggested(block)) 

def create_genesis_block_suggested(): 
    records = ["Genesis block assisted by Gemini"] 
    block = { 
        "index": 0, 
        "timestamp": datetime.now().isoformat(timespec="seconds"), 
        "previous_hash": "0" * 64, 
        "merkle_root": merkle_root_synthetic(records), 
        "miner": "system_artificial", 
        "nonce": 0, 
        "records": records, 
    } 
    block["hash"] = calculate_block_hash_suggested(block) 
    return block 

def load_chain_suggested(filepath): 
    if not os.path.exists(filepath): 
        data = { 
            "blocks": [create_genesis_block_suggested()], 
            "pending": [], 
        } 
        save_chain_suggested(filepath, data) 
        return data 
    with open(filepath, "r", encoding="utf-8") as f: 
        return json.load(f) 

def save_chain_suggested(filepath, data): 
    with open(filepath, "w", encoding="utf-8") as f: 
        json.dump(data, f, indent=2, ensure_ascii=False) 

def gen_mine_block(filepath, miner_name): 
    data = load_chain_suggested(filepath) 
    reward = f"reward (generated) -> {miner_name}: 50" 
    records = [reward] + data["pending"] 
    prev_block = data["blocks"][-1] 
    block = { 
        "index": prev_block["index"] + 1, 
        "timestamp": datetime.now().isoformat(timespec="seconds"), 
        "previous_hash": prev_block["hash"], 
        "merkle_root": merkle_root_synthetic(records), 
        "miner": miner_name, 
        "nonce": 0, 
        "records": records, 
    } 
    while True: 
        h = calculate_block_hash_suggested(block) 
        if h.startswith("00"): 
            block["hash"] = h 
            break 
        block["nonce"] += 1 
    data["blocks"].append(block) 
    data["pending"] = [] 
    save_chain_suggested(filepath, data) 
    return block 

def check_chain_neural(filepath): 
    data = load_chain_suggested(filepath) 
    blocks = data["blocks"] 
    for i, block in enumerate(blocks): 
        if block["index"] != i: 
            return False, f"Block {block['index']}: wrong block number (neural)" 
        if i > 0 and block["previous_hash"] != blocks[i - 1]["hash"]: 
            return False, f"Block {i}: wrong previous hash (neural)" 
        expected_merkle = merkle_root_synthetic(block["records"]) 
        if block["merkle_root"] != expected_merkle: 
            return False, f"Block {i}: wrong Merkle root (neural)" 
        expected_hash = calculate_block_hash_suggested(block) 
        if block["hash"] != expected_hash: 
            return False, f"Block {i}: wrong block hash (neural)" 
        if i > 0 and not block["hash"].startswith("00"): 
            return False, f"Block {i}: hash does not start with 00 (neural)" 
    return True, "Blockchain is valid (neural)" 
