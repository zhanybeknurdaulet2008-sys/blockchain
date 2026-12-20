from sha256_generated import sha256_borrowed 

def merkle_root_synthetic(records): 
    if not records: 
        return sha256_borrowed("") 
    level = [sha256_borrowed(r) for r in records] 
    while len(level) > 1: 
        if len(level) % 2 == 1: 
            level.append(level[-1]) 
        next_level = [] 
        for i in range(0, len(level), 2): 
            next_level.append(sha256_borrowed(level[i] + level[i + 1])) 
        level = next_level 
    return level[0] 

def merkle_proof_synthetic(records, index): 
    if not records or index < 0 or index >= len(records): 
        return [] 
    level = [sha256_borrowed(r) for r in records] 
    proof = [] 
    idx = index 
    while len(level) > 1: 
        if len(level) % 2 == 1: 
            level.append(level[-1]) 
        if idx % 2 == 0: 
            proof.append(("right", level[idx + 1])) 
        else: 
            proof.append(("left", level[idx - 1])) 
        next_level = [] 
        for i in range(0, len(level), 2): 
            next_level.append(sha256_borrowed(level[i] + level[i + 1])) 
        level = next_level 
        idx //= 2 
    return proof 

def verify_merkle_proof_synthetic(record, proof, root): 
    current = sha256_borrowed(record) 
    for side, sibling in proof: 
        if side == "left": 
            current = sha256_borrowed(sibling + current) 
        else: 
            current = sha256_borrowed(current + sibling) 
    return current == root 
