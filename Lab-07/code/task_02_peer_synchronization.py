import copy

class Node:
    def __init__(self, node_name):
        self.node_name = node_name

        self.blockchain = [
            {
                "index": 0,
                "data": "Genesis Block"
            }
        ]

    def mine_block(self, data):
        new_block = {
            "index": len(self.blockchain),
            "data": data
        }

        self.blockchain.append(new_block)

        print(f"{self.node_name} mined a new block.")

    def sync_with_node(self, other_node):
        if len(other_node.blockchain) > len(self.blockchain):

            self.blockchain = copy.deepcopy(
                other_node.blockchain
            )

            print(
                f"{self.node_name} synchronized "
                f"with {other_node.node_name}"
            )

        else:
            print(
                f"{self.node_name} is already up to date."
            )

    def display_blockchain(self):
        print(f"\n===== {self.node_name} Blockchain =====")

        for block in self.blockchain:
            print(
                f"Block {block['index']}: "
                f"{block['data']}"
            )

        print(f"Total Blocks: {len(self.blockchain)}")

node1 = Node("Node1")
node2 = Node("Node2")
node3 = Node("Node3")

node1.mine_block("Transaction Data from Node1")

node2.sync_with_node(node1)
node3.sync_with_node(node1)

node1.display_blockchain()
node2.display_blockchain()
node3.display_blockchain()

same_count = (
    len(node1.blockchain)
    == len(node2.blockchain)
    == len(node3.blockchain)
)

same_data = (
    node1.blockchain
    == node2.blockchain
    == node3.blockchain
)

print("\n===== SYNCHRONIZATION RESULT =====")
print("All nodes have same number of blocks:", same_count)
print("All blockchains are identical:", same_data)

if same_count and same_data:
    print("All nodes synchronized successfully!")
else:
    print("Synchronization failed!")
