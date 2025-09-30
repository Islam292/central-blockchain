from hashlib import sha256
import json
import time

from flask import Flask
app = Flask(__name__)


class Block:
    index: int
    timestamp: float
    data: str
    previous_hash: str
    nonce: int
    hash: str

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }

class CentralBlockchain:
    def __init__(self, difficulty: int = 4):
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = self._create_block(0, time.time(), "Genesis Block", "0", 0, self._calculate_hash(0, time.time(), "Genesis Block", "0", 0))
        self.chain.append(genesis)

    def _calculate_hash(self, index, timestamp, data, previous_hash, nonce) -> str:
        value = f"{index}{timestamp}{data}{previous_hash}{nonce}"
        return hashlib.sha256(value.encode()).hexdigest()

    def _create_block(self, index, timestamp, data, previous_hash, nonce, hash_val) -> Block:
        return Block(index=index, timestamp=timestamp, data=data, previous_hash=previous_hash, nonce=nonce, hash=hash_val)


    def setBlock(self, data: str) -> Block:
        prev = self.chain[-1]
        index = prev.index + 1
        timestamp = time.time()
        nonce = 0
        hash_val = self._calculate_hash(index, timestamp, data, prev.hash, nonce)
        block = self._create_block(index, timestamp, data, prev.hash, nonce, hash_val)
        self.chain.append(block)
        return block


    def getBlock(self, index: int) -> Optional[Block]:
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None


    def blocksExplorer(self) -> List[dict]:
        return [b.to_dict() for b in self.chain]


    def mineBlock(self, data: str) -> Block:
        prev = self.chain[-1]
        index = prev.index + 1
        timestamp = time.time()
        prefix = "0" * self.difficulty
        nonce = 0
        while True:
            hash_val = self._calculate_hash(index, timestamp, data, prev.hash, nonce)
            if hash_val.startswith(prefix):
                break
            nonce += 1
        block = self._create_block(index, timestamp, data, prev.hash, nonce, hash_val)
        self.chain.append(block)
        return block


central_chain = CentralBlockchain(difficulty=4)


@app.route("/blocks", methods=["GET"])
def list_blocks():
    return jsonify(central_chain.blocksExplorer()), 200

@app.route("/get_block/<int:index>", methods=["GET"])
def get_block(index):
    b = central_chain.getBlock(index)
    if b:
        return jsonify(b.to_dict()), 200
    return jsonify({"error": "Block not found"}), 404

@app.route("/set_block", methods=["POST"])
def set_block_route():
    payload = request.json or {}
    data = payload.get("data", "")
    if data == "":
        return jsonify({"error": "Missing 'data' in body"}), 400
    block = central_chain.setBlock(data)
    return jsonify(block.to_dict()), 201

@app.route("/mine_block", methods=["POST"])
def mine_block_route():
    payload = request.json or {}
    data = payload.get("data", "")
    if data == "":
        return jsonify({"error": "Missing 'data' in body"}), 400
    block = central_chain.mineBlock(data)
    return jsonify(block.to_dict()), 201

@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "length": len(central_chain.chain),
        "difficulty": central_chain.difficulty,
        "latest_hash": central_chain.chain[-1].hash
    }), 200

if __name__ == "__main__":
    