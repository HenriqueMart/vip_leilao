# vip_leilao

A TCP-based real-time auction system written in Python (standard library only).

## How it works

- **server.py** — The auction server. Accepts multiple bidder clients, broadcasts auction updates, tracks the current highest bid and winner, and ends with a countdown timer.
- **client.py** — The auction client. Connects to the server, sends bids, and listens concurrently for server broadcast messages.

## Running

### Server
```
python3 server.py
```
You will be prompted to enter:
- Item name
- Starting price
- Auction duration (in seconds)
- Server address (default: localhost)
- Port (default: 10000)

### Client
```
python3 client.py
```
You will be prompted to enter:
- Server address
- Port
- Your nickname

Then type bid amounts and press Enter. Type `sair` to exit.
