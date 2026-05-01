# vip_leilao

## Project Overview
A TCP-based real-time auction (leilão) system written entirely in Python using the standard library only (no external dependencies).

## Architecture
- **server.py** — Multi-threaded TCP auction server. Prompts interactively for item name, starting price, duration, address, and port at startup. Handles multiple concurrent bidder connections, broadcasts updates to all clients, and manages a countdown timer thread.
- **client.py** — TCP auction client. Prompts for server address, port, and nickname. Sends bids and listens for server broadcasts via a background thread.

## Tech Stack
- Language: Python 3
- Dependencies: Standard library only (`socket`, `threading`, `time`, `sys`)
- No web framework, no database, no build system

## Workflow
- The "Start application" workflow runs `python3 server.py` in console mode.
- The server requires interactive input at startup (item name, price, duration, address, port).
- Clients connect separately by running `python3 client.py` from a terminal.

## Notes
- Server default: `localhost:10000`
- Indentation bugs from the original repo were fixed during import.
- The `client.py` had a dead-code bug (print after break) that was also fixed.
