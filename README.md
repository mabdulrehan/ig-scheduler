# IG Scheduler Bot

A small scheduler to post images/captions to an Instagram Business account using the Instagram Graph API.

## Features
- Schedule posts
- Uses environment vars for secrets
- CLI + scheduler

## Quickstart
1. Create a virtualenv: `python3 -m venv venv && source venv/bin/activate`
2. Install: `pip install -r requirements.txt`
3. Create `.env` with your credentials (see `.env.example`)
4. Run `python run_scheduler.py`

## License
MIT
