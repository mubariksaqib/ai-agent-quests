# Daily Trends Digest Agent

An automated agent that reads 5 RSS feeds from the Tech industry and writes a daily 5-bullet digest. Each bullet includes:
- The news headline
- Source link
- An actionable social media post idea for a brand

## How it Works
1. Fetches latest article from 5 different tech RSS feeds (TechCrunch, The Verge, Wired, Ars Technica, Engadget).
2. Parses the XML data using Python's built-in libraries.
3. Outputs a 5-bullet daily digest.

## Run
```bash
py digest_agent.py
