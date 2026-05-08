import hashlib
import time

class Block:

    def __init__(self, index, transactions, previous_hash):

        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.mine_block()

    def calculate_hash(self):

        block_data = (
            str(self.index) +
            str(self.timestamp) +
            str(self.transactions) +
            str(self.previous_hash) +
            str(self.nonce)
        )

        return hashlib.sha256(block_data.encode()).hexdigest()

    def mine_block(self, difficulty=4):

        print(f"\nMining Block {self.index}...")

        target = "0" * difficulty

        while True:

            hash_result = self.calculate_hash()

            if hash_result.startswith(target):

                print("Block Mined Successfully")
                print("Nonce Value :", self.nonce)
                print("Hash :", hash_result)

                return hash_result

            self.nonce += 1


class Blockchain:

    def __init__(self):

        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):

        return Block(0, ["Genesis Block"], "0")

    def get_latest_block(self):

        return self.chain[-1]

    def add_block(self, transactions):

        previous_block = self.get_latest_block()

        new_block = Block(
            len(self.chain),
            transactions,
            previous_block.hash
        )

        self.chain.append(new_block)

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():

                return False

            if current.previous_hash != previous.hash:

                return False

        return True


# Main Program

crypto = Blockchain()

crypto.add_block([
    "Alice sent 2 BTC to Bob",
    "Bob sent 1 BTC to Charlie"
])

crypto.add_block([
    "Charlie sent 0.5 BTC to David",
    "David sent 0.2 BTC to Eva"
])

print("\n========== BLOCKCHAIN DATA ==========")

for block in crypto.chain:

    print("\n----------------------------------")
    print("Block :", block.index)
    print("Time :", block.timestamp)
    print("Transactions :")

    for tx in block.transactions:

        print("  ->", tx)

    print("Previous Hash :", block.previous_hash)
    print("Current Hash  :", block.hash)

print("\n========== SECURITY CHECK ==========")

if crypto.is_chain_valid():

    print("Blockchain is Secure")
else:

    print("Blockchain has been Hacked")