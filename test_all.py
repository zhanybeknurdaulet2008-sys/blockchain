import os 
import unittest 
from sha256_generated import sha256_borrowed, avalanche_diff_artificial 
from merkle_generated import merkle_root_synthetic, merkle_proof_synthetic, verify_merkle_proof_synthetic 
from blockchain_generated import gen_mine_block, check_chain_neural, load_chain_suggested, save_chain_suggested 

class TestBlockchainArtificial(unittest.TestCase): 
    def test_sha256_vectors_artificial(self): 
        self.assertEqual( 
            sha256_borrowed(""), 
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", 
        ) 
        self.assertEqual( 
            sha256_borrowed("abc"), 
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", 
        ) 
        self.assertGreater(avalanche_diff_artificial("abc", "abd"), 0) 

    def test_merkle_vectors_artificial(self): 
        self.assertEqual( 
            merkle_root_synthetic(["a", "b"]), 
            "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da", 
        ) 
        self.assertEqual( 
            merkle_root_synthetic(["a", "b", "c"]), 
            "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38", 
        ) 
        proof = merkle_proof_synthetic(["a", "b", "c"], 1) 
        self.assertTrue(verify_merkle_proof_synthetic("b", proof, merkle_root_synthetic(["a", "b", "c"]))) 

    def test_mining_and_verify_artificial(self): 
        test_file = "test_chain_temp.json" 
        if os.path.exists(test_file): 
            os.remove(test_file) 
        block = gen_mine_block(test_file, "MinerTest_artificial") 
        self.assertTrue(block["hash"].startswith("00")) 
        valid, _ = check_chain_neural(test_file) 
        self.assertTrue(valid) 
        data = load_chain_suggested(test_file) 
        data["blocks"][1]["records"][0] = "tampered" 
        save_chain_suggested(test_file, data) 
        valid_after, msg = check_chain_neural(test_file) 
        self.assertFalse(valid_after) 
        self.assertIn("Block 1", msg) 
        os.remove(test_file) 

if __name__ == "__main__": 
    unittest.main() 
