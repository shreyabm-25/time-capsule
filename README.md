# Time Capsule – Letters to Your Future Self

A menu-driven Python application that stores messages as digital time capsules locked until a chosen unlock date (`DD-MM-YYYY`).

## Features
- Create time capsules with validation (blocks empty titles, duplicate titles, and past dates)
- View all capsules with unlock dates and live status (`Locked` or `Ready`) without revealing locked messages
- Open ready capsules or view exact days remaining for locked ones
- Find the next locked capsule scheduled to unlock
- Persistent JSON storage (`capsules.json`) so locks survive program restarts

## How to Run
```bash
python main.py
