# Quick Start Guide

Get up and running in 5 minutes!

## 1. Run Setup (Windows)

```bash
setup.bat
```

Or manually:

```bash
pip install -r requirements.txt
cp .env.example .env
```

## 2. Get API Credentials

### Reddit API (Required)
1. Go to: https://www.reddit.com/prefs/apps
2. Click "Create App"
3. Select "script"
4. Copy the client ID and secret

### Anthropic API (Required)
1. Go to: https://console.anthropic.com/
2. Create API key
3. Copy the key (starts with `sk-ant-`)

### News API (Optional)
1. Go to: https://newsapi.org/register
2. Get free API key (100 requests/day)

## 3. Edit .env File

Open `.env` in a text editor and fill in your credentials:

```env
REDDIT_CLIENT_ID=paste_here
REDDIT_CLIENT_SECRET=paste_here
REDDIT_USERNAME=your_reddit_username
REDDIT_PASSWORD=your_reddit_password

ANTHROPIC_API_KEY=sk-ant-paste_here

NEWS_API_KEY=paste_here_or_leave_blank
```

## 4. Test It

```bash
# Verify config
python config.py

# Test news fetching
python news_fetcher.py

# Test AI comments
python ai_commentator.py

# Make a test post (only if 48 hours since last post)
python reddit_poster.py
```

## 5. Run Continuously

Option A: Background scheduler (recommended)

```bash
python run_scheduler.py
```

Option B: Windows Task Scheduler
- See README.md for detailed instructions
- Set to run `reddit_poster.py` every 6 hours

## How It Works

1. Script checks if 48 hours have passed since last post
2. If yes, searches for real estate horror story articles
3. Generates contextual Wayber-themed comment using AI
4. Posts to Reddit with the comment
5. Saves state to avoid duplicates

## Default Settings

- Posts every 2 days (48 hours ± 4 hour variation)
- Searches for agent/brokerage problems and horror stories
- Posts to r/wayber (configurable in .env)
- Keeps track of last 100 posted articles

## Troubleshooting

**"Missing required environment variables"**
- Edit .env and fill in all required fields

**"No articles found"**
- Normal if no recent news matches the search
- Try running again later

**"Authentication failed"**
- Check Reddit credentials are correct
- Ensure Reddit account has verified email

## Next Steps

- Read full README.md for detailed documentation
- Customize search queries in `news_fetcher.py`
- Adjust posting frequency in `reddit_poster.py`
- Modify comment style in the AI prompt in `ai_commentator.py`
