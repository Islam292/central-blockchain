# Centralized Blockchain (Python)

This project implements a **centralized blockchain** (a single authoritative server that stores the chain) with:
- `setBlock(data)` — add a block directly (trusted central insertion)
- `getBlock(index)` — retrieve a block by index
- `blocksExplorer()` — list all blocks
- `mineBlock(data)` — mine a block with simple Proof-of-Work (configurable difficulty)

It also provides a small Flask HTTP API to interact with the chain.

## Files
- `main.py` — implementation + Flask server
- `requirements.txt` — required Python packages

## Run locally
1. Create a virtual environment (optional) and install dependencies:
```bash
python -m venv venv
source venv/bin/activate   # on Windows: venv\\Scripts\\activate
pip install -r requirements.txt
```

2. Start server:
```bash
python main.py
```

3. API examples:
- List blocks: `GET http://127.0.0.1:5000/blocks`
- Get block: `GET http://127.0.0.1:5000/get_block/1`
- Add block (trusted): `POST http://127.0.0.1:5000/set_block` with JSON `{"data": "my data"}`
- Mine block (PoW): `POST http://127.0.0.1:5000/mine_block` with JSON `{"data": "my data"}`

## Upload to GitHub
1. Create a repository on GitHub (via web UI).
2. From this project directory:
```bash
git init
git add .
git commit -m "Initial commit - Centralized blockchain"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```
Replace `YOUR_USERNAME` and `YOUR_REPO` with your GitHub username and repo name.

## Notes
This is a learning/demo centralized blockchain (not a secure production blockchain). The server trusts whoever can call `set_block`. Use `mine_block` when you want to demonstrate PoW.
