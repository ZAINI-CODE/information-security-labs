import hashlib
import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.mining_reward = 50
        self.wallets = {}

        self.chain.append({
            "index": 0,
            "data": "Genesis Block",
            "miner": "None",
            "reward": 0
        })

    def mine_block(self, miner_address):
        block_number = len(self.chain)

        new_block = {
            "index": block_number,
            "data": "New Block Mined",
            "miner": miner_address,
            "reward": self.mining_reward
        }

        block_data = str(new_block).encode()
        new_block["hash"] = hashlib.sha256(
            block_data
        ).hexdigest()

        self.chain.append(new_block)

        if miner_address not in self.wallets:
            self.wallets[miner_address] = 0

        self.wallets[miner_address] += self.mining_reward

        print(f"Block {block_number} mined by {miner_address}")
        print(f"Reward received: {self.mining_reward} coins\n")

    def print_rewards(self):
        print("===== MINER REWARDS =====")

        for miner, balance in self.wallets.items():
            print(f"{miner}: {balance} coins")

blockchain = Blockchain()

blockchain.mine_block("Miner_A")
blockchain.mine_block("Miner_B")
blockchain.mine_block("Miner_A")

blockchain.print_rewards()
